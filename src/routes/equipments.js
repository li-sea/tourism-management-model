const express = require('express');
const router = express.Router();
const { getDB } = require('../database');

// 生成设备编号
function generateFaultNo() {
  const date = new Date();
  const dateStr = date.toISOString().slice(0, 10).replace(/-/g, '');
  const random = Math.floor(Math.random() * 1000).toString().padStart(3, '0');
  return `FLT${dateStr}${random}`;
}

// 1. 获取设备列表
router.get('/', (req, res) => {
  try {
    const db = getDB();
    const { status, type, area, project_id } = req.query;
    
    let whereClause = 'WHERE 1=1';
    const params = [];
    
    if (status) {
      whereClause += ' AND status = ?';
      params.push(status);
    }
    
    if (type) {
      whereClause += ' AND equipment_type = ?';
      params.push(type);
    }
    
    if (area) {
      whereClause += ' AND location_area = ?';
      params.push(area);
    }
    
    if (project_id) {
      whereClause += ' AND project_id = ?';
      params.push(project_id);
    }
    
    const stmt = db.prepare(`
      SELECT 
        id, equipment_code, equipment_name, equipment_type,
        location_area, capacity_per_hour, status, health_score,
        health_level, next_inspection_date, created_at
      FROM equipments
      ${whereClause}
      ORDER BY equipment_code ASC
    `);
    
    const equipments = stmt.all(...params);
    
    res.json({
      success: true,
      total: equipments.length,
      data: equipments
    });
    
  } catch (error) {
    console.error('获取设备列表失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 2. 获取设备详情
router.get('/:id', (req, res) => {
  try {
    const db = getDB();
    const { id } = req.params;
    
    const stmt = db.prepare(`SELECT * FROM equipments WHERE id = ?`);
    const equipment = stmt.get(id);
    
    if (!equipment) {
      return res.status(404).json({
        success: false,
        message: '设备不存在'
      });
    }
    
    // 获取最近故障记录
    const faultStmt = db.prepare(`
      SELECT * FROM fault_logs 
      WHERE equipment_id = ? 
      ORDER BY fault_date DESC 
      LIMIT 5
    `);
    const recent_faults = faultStmt.all(id);
    
    // 获取今日运营数据
    const today = new Date().toISOString().slice(0, 10);
    const operationStmt = db.prepare(`
      SELECT * FROM operation_logs 
      WHERE equipment_id = ? AND operation_date = ?
    `);
    const today_stats = operationStmt.get(id, today);
    
    res.json({
      success: true,
      data: {
        ...equipment,
        recent_faults,
        today_stats: today_stats || {}
      }
    });
    
  } catch (error) {
    console.error('获取设备详情失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 3. 创建故障记录
router.post('/:id/faults', (req, res) => {
  try {
    const db = getDB();
    const { id } = req.params;
    const {
      fault_type,
      fault_subtype,
      severity,
      description,
      reporter_name,
      downtime_hours,
      affected_guests
    } = req.body;
    
    // 验证必填字段
    if (!fault_type || !severity || !description) {
      return res.status(400).json({
        success: false,
        message: '缺少必填字段：fault_type, severity, description'
      });
    }
    
    const fault_no = generateFaultNo();
    const now = new Date().toISOString();
    const today = now.slice(0, 10);
    const time = now.slice(11, 19);
    
    const stmt = db.prepare(`
      INSERT INTO fault_logs (
        fault_no, equipment_id, fault_date, fault_time, report_time,
        reporter_name, fault_type, fault_subtype, severity,
        description, downtime_hours, affected_guests, status
      ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `);
    
    const result = stmt.run(
      fault_no,
      id,
      today,
      time,
      now,
      reporter_name || '系统',
      fault_type,
      fault_subtype || 'other',
      severity,
      description,
      downtime_hours || 0,
      affected_guests || 0,
      'open'
    );
    
    // 更新设备状态
    if (severity === 'critical' || severity === 'major') {
      const updateStmt = db.prepare(`
        UPDATE equipments SET status = 'maintenance' WHERE id = ?
      `);
      updateStmt.run(id);
    }
    
    res.json({
      success: true,
      fault_id: result.lastInsertRowid,
      fault_no: fault_no,
      message: '故障记录创建成功'
    });
    
  } catch (error) {
    console.error('创建故障记录失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 4. 获取设备健康度
router.get('/:id/health', (req, res) => {
  try {
    const db = getDB();
    const { id } = req.params;
    
    // 获取设备基本信息
    const equipmentStmt = db.prepare(`
      SELECT health_score, health_level, status FROM equipments WHERE id = ?
    `);
    const equipment = equipmentStmt.get(id);
    
    if (!equipment) {
      return res.status(404).json({
        success: false,
        message: '设备不存在'
      });
    }
    
    // 获取最近 30 天故障统计
    const thirtyDaysAgo = new Date();
    thirtyDaysAgo.setDate(thirtyDaysAgo.getDate() - 30);
    const dateStr = thirtyDaysAgo.toISOString().slice(0, 10);
    
    const faultStmt = db.prepare(`
      SELECT 
        COUNT(*) as total_faults,
        SUM(CASE WHEN severity = 'critical' THEN 1 ELSE 0 END) as critical_count,
        SUM(CASE WHEN severity = 'major' THEN 1 ELSE 0 END) as major_count,
        SUM(CASE WHEN severity = 'medium' THEN 1 ELSE 0 END) as medium_count,
        SUM(CASE WHEN severity = 'minor' THEN 1 ELSE 0 END) as minor_count,
        SUM(downtime_hours) as total_downtime
      FROM fault_logs
      WHERE equipment_id = ? AND fault_date >= ?
    `);
    const faultStats = faultStmt.get(id, dateStr);
    
    // 计算健康趋势
    let trend = 'stable';
    if (faultStats.total_faults > 5) {
      trend = 'down';
    } else if (faultStats.total_faults === 0) {
      trend = 'up';
    }
    
    // 风险因素分析
    const risk_factors = [];
    if (faultStats.critical_count > 0) {
      risk_factors.push({
        factor: '存在严重故障',
        severity: 'high',
        action: '立即检查'
      });
    }
    if (equipment.status === 'maintenance') {
      risk_factors.push({
        factor: '设备处于维护状态',
        severity: 'medium',
        action: '跟进维护进度'
      });
    }
    
    // 建议措施
    const recommendations = [];
    if (faultStats.total_faults > 3) {
      recommendations.push('建议安排全面检查');
    }
    if (equipment.health_score < 75) {
      recommendations.push('健康度较低，建议预防性维护');
    }
    
    res.json({
      success: true,
      health: {
        overall_score: equipment.health_score,
        health_level: equipment.health_level,
        trend: trend,
        dimensions: {
          mechanical: { score: equipment.health_score, trend: trend },
          electrical: { score: equipment.health_score, trend: trend },
          safety: { score: equipment.health_score, trend: trend },
          operational: { score: equipment.health_score, trend: trend }
        },
        risk_factors: risk_factors,
        recommendations: recommendations,
        stats: {
          total_faults: faultStats.total_faults,
          critical_count: faultStats.critical_count,
          major_count: faultStats.major_count,
          total_downtime: faultStats.total_downtime
        }
      }
    });
    
  } catch (error) {
    console.error('获取健康度失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 5. 故障预测接口（AI 模型预留）
router.post('/:id/predict-fault', (req, res) => {
  try {
    const db = getDB();
    const { id } = req.params;
    const { prediction_horizon = '7d' } = req.body;
    
    // 获取设备信息
    const equipmentStmt = db.prepare(`SELECT * FROM equipments WHERE id = ?`);
    const equipment = equipmentStmt.get(id);
    
    if (!equipment) {
      return res.status(404).json({
        success: false,
        message: '设备不存在'
      });
    }
    
    // 获取历史故障数据
    const faultStmt = db.prepare(`
      SELECT * FROM fault_logs 
      WHERE equipment_id = ? 
      ORDER BY fault_date DESC 
      LIMIT 20
    `);
    const faultHistory = faultStmt.all(id);
    
    // TODO: 接入 AI 模型进行故障预测
    // 目前使用简单规则
    
    let fault_probability = 0.1;
    let risk_level = 'low';
    const contributing_factors = [];
    const recommendations = [];
    
    // 基于健康度评估
    if (equipment.health_score < 60) {
      fault_probability += 0.3;
      contributing_factors.push('健康度较低');
    }
    
    // 基于最近故障频率
    if (faultHistory.length > 5) {
      fault_probability += 0.2;
      contributing_factors.push('近期故障频繁');
    }
    
    // 基于设备状态
    if (equipment.status === 'maintenance') {
      fault_probability += 0.1;
      contributing_factors.push('设备处于维护状态');
    }
    
    // 确定风险等级
    if (fault_probability > 0.5) {
      risk_level = 'high';
      recommendations.push('建议立即安排检查');
    } else if (fault_probability > 0.3) {
      risk_level = 'medium';
      recommendations.push('建议 48 小时内检查');
    } else {
      risk_level = 'low';
      recommendations.push('正常运行，定期维护');
    }
    
    // 预测故障类型（简化版）
    const predicted_fault_type = faultHistory.length > 0 
      ? faultHistory[0].fault_type 
      : 'unknown';
    
    // 预测日期
    const predicted_date = new Date();
    predicted_date.setDate(predicted_date.getDate() + 7);
    
    res.json({
      success: true,
      prediction: {
        fault_probability: parseFloat(fault_probability.toFixed(2)),
        risk_level: risk_level,
        predicted_fault_type: predicted_fault_type,
        predicted_date: predicted_date.toISOString().slice(0, 10),
        confidence: 0.6,
        contributing_factors: contributing_factors,
        recommendations: recommendations
      }
    });
    
  } catch (error) {
    console.error('故障预测失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 6. 获取设备统计
router.get('/reports/summary', (req, res) => {
  try {
    const db = getDB();
    
    // 设备总数统计
    const totalStmt = db.prepare(`
      SELECT 
        COUNT(*) as total,
        SUM(CASE WHEN status = 'active' THEN 1 ELSE 0 END) as active,
        SUM(CASE WHEN status = 'maintenance' THEN 1 ELSE 0 END) as maintenance,
        SUM(CASE WHEN status = 'inactive' THEN 1 ELSE 0 END) as inactive
      FROM equipments
    `);
    const totalStats = totalStmt.get();
    
    // 健康度分布
    const healthStmt = db.prepare(`
      SELECT 
        SUM(CASE WHEN health_score >= 90 THEN 1 ELSE 0 END) as excellent,
        SUM(CASE WHEN health_score >= 75 AND health_score < 90 THEN 1 ELSE 0 END) as good,
        SUM(CASE WHEN health_score >= 60 AND health_score < 75 THEN 1 ELSE 0 END) as fair,
        SUM(CASE WHEN health_score < 60 THEN 1 ELSE 0 END) as poor
      FROM equipments
    `);
    const healthStats = healthStmt.get();
    
    // 故障统计
    const faultStmt = db.prepare(`
      SELECT 
        COUNT(*) as total_faults,
        SUM(downtime_hours) as total_downtime,
        AVG(downtime_hours) as avg_downtime
      FROM fault_logs
      WHERE fault_date >= date('now', '-30 days')
    `);
    const faultStats = faultStmt.get();
    
    res.json({
      success: true,
      summary: {
        total_equipment: totalStats.total,
        status_distribution: {
          active: totalStats.active,
          maintenance: totalStats.maintenance,
          inactive: totalStats.inactive
        },
        health_distribution: {
          excellent: healthStats.excellent,
          good: healthStats.good,
          fair: healthStats.fair,
          poor: healthStats.poor
        },
        fault_stats: {
          total_faults: faultStats.total_faults,
          total_downtime: faultStats.total_downtime,
          avg_downtime: parseFloat(faultStats.avg_downtime || 0).toFixed(2)
        }
      }
    });
    
  } catch (error) {
    console.error('获取设备统计失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

module.exports = router;
