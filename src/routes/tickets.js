const express = require('express');
const router = express.Router();
const { getDB } = require('../database');

// 生成工单号
function generateTicketNo() {
  const date = new Date();
  const dateStr = date.toISOString().slice(0, 10).replace(/-/g, '');
  const random = Math.floor(Math.random() * 1000).toString().padStart(3, '0');
  return `TKT${dateStr}${random}`;
}

// 1. 创建工单
router.post('/', (req, res) => {
  try {
    const db = getDB();
    const {
      ticket_type,
      level,
      channel,
      theme,
      description,
      content,
      customer,
      emotion_level,
      project_id
    } = req.body;
    
    // 验证必填字段
    if (!ticket_type || !channel || !theme || !content) {
      return res.status(400).json({
        success: false,
        message: '缺少必填字段：ticket_type, channel, theme, content'
      });
    }
    
    const ticket_no = generateTicketNo();
    const now = new Date().toISOString();
    
    const stmt = db.prepare(`
      INSERT INTO tickets (
        ticket_no, ticket_type, level, channel, theme, description, content,
        customer_name, customer_phone, customer_contact,
        status, priority, accept_time, project_id
      ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `);
    
    const result = stmt.run(
      ticket_no,
      ticket_type,
      level || 'level_1_normal',
      channel,
      theme,
      description || '',
      content,
      customer?.name || null,
      customer?.phone || null,
      customer?.contact_preference || null,
      'open',
      1,
      now,
      project_id || null
    );
    
    // 记录工单流转
    const workflowStmt = db.prepare(`
      INSERT INTO ticket_workflow (ticket_id, action, operator_role, comment)
      VALUES (?, ?, ?, ?)
    `);
    workflowStmt.run(result.lastInsertRowid, 'create', 'system', '工单创建');
    
    res.json({
      success: true,
      ticket_id: result.lastInsertRowid,
      ticket_no: ticket_no,
      message: '工单创建成功'
    });
    
  } catch (error) {
    console.error('创建工单失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 2. 获取工单列表
router.get('/', (req, res) => {
  try {
    const db = getDB();
    const {
      status,
      level,
      ticket_type,
      channel,
      page = 1,
      size = 20,
      project_id
    } = req.query;
    
    const offset = (page - 1) * size;
    
    let whereClause = 'WHERE 1=1';
    const params = [];
    
    if (status) {
      whereClause += ' AND status = ?';
      params.push(status);
    }
    
    if (level) {
      whereClause += ' AND level = ?';
      params.push(level);
    }
    
    if (ticket_type) {
      whereClause += ' AND ticket_type = ?';
      params.push(ticket_type);
    }
    
    if (channel) {
      whereClause += ' AND channel = ?';
      params.push(channel);
    }
    
    if (project_id) {
      whereClause += ' AND project_id = ?';
      params.push(project_id);
    }
    
    // 获取总数
    const countStmt = db.prepare(`SELECT COUNT(*) as total FROM tickets ${whereClause}`);
    const total = countStmt.get(...params).total;
    
    // 获取数据
    const selectStmt = db.prepare(`
      SELECT 
        id, ticket_no, ticket_type, level, channel, theme, description,
        status, priority, customer_name, customer_phone,
        accept_time, handler_name, close_time, satisfaction_score,
        created_at
      FROM tickets
      ${whereClause}
      ORDER BY created_at DESC
      LIMIT ? OFFSET ?
    `);
    
    const tickets = selectStmt.all(...params, parseInt(size), offset);
    
    res.json({
      success: true,
      total: total,
      page: parseInt(page),
      size: parseInt(size),
      data: tickets
    });
    
  } catch (error) {
    console.error('获取工单列表失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 3. 获取工单详情
router.get('/:id', (req, res) => {
  try {
    const db = getDB();
    const { id } = req.params;
    
    const stmt = db.prepare(`
      SELECT * FROM tickets WHERE id = ?
    `);
    
    const ticket = stmt.get(id);
    
    if (!ticket) {
      return res.status(404).json({
        success: false,
        message: '工单不存在'
      });
    }
    
    // 获取工单流转记录
    const workflowStmt = db.prepare(`
      SELECT * FROM ticket_workflow WHERE ticket_id = ? ORDER BY action_time ASC
    `);
    const workflow = workflowStmt.all(id);
    
    res.json({
      success: true,
      data: {
        ...ticket,
        workflow
      }
    });
    
  } catch (error) {
    console.error('获取工单详情失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 4. 更新工单状态
router.put('/:id/status', (req, res) => {
  try {
    const db = getDB();
    const { id } = req.params;
    const { status, handler_name, solution, compensation_amount, comment } = req.body;
    
    const now = new Date().toISOString();
    
    const stmt = db.prepare(`
      UPDATE tickets 
      SET status = ?, 
          handler_name = ?,
          solution = ?,
          compensation_amount = ?,
          handle_time = ?,
          updated_at = ?
      WHERE id = ?
    `);
    
    stmt.run(status, handler_name, solution, compensation_amount, now, now, id);
    
    // 记录流转
    const workflowStmt = db.prepare(`
      INSERT INTO ticket_workflow (ticket_id, action, operator_role, comment)
      VALUES (?, ?, ?, ?)
    `);
    workflowStmt.run(id, `update_status_${status}`, 'handler', comment || '');
    
    res.json({
      success: true,
      message: '工单状态更新成功'
    });
    
  } catch (error) {
    console.error('更新工单状态失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 5. 关闭工单（结案）
router.put('/:id/close', (req, res) => {
  try {
    const db = getDB();
    const { id } = req.params;
    const { satisfaction_score, satisfaction_comment, comment } = req.body;
    
    const now = new Date().toISOString();
    
    const stmt = db.prepare(`
      UPDATE tickets 
      SET status = 'closed',
          satisfaction_score = ?,
          satisfaction_comment = ?,
          close_time = ?,
          updated_at = ?
      WHERE id = ?
    `);
    
    stmt.run(satisfaction_score, satisfaction_comment, now, now, id);
    
    // 记录流转
    const workflowStmt = db.prepare(`
      INSERT INTO ticket_workflow (ticket_id, action, operator_role, comment)
      VALUES (?, ?, ?, ?)
    `);
    workflowStmt.run(id, 'close', 'handler', comment || '工单结案');
    
    res.json({
      success: true,
      message: '工单已关闭'
    });
    
  } catch (error) {
    console.error('关闭工单失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 6. 获取 KPI 统计
router.get('/reports/kpi', (req, res) => {
  try {
    const db = getDB();
    const { month, project_id } = req.query;
    
    // 计算 KPI
    const kpiData = {
      completion_rate: { target: 85, actual: 0, status: '计算中' },
      satisfaction_rate: { target: 85, actual: 0, status: '计算中' },
      quality_rate: { target: 85, actual: 0, status: '计算中' }
    };
    
    // 获取统计数据
    let whereClause = 'WHERE 1=1';
    const params = [];
    
    if (month) {
      whereClause += " AND strftime('%Y-%m', created_at) = ?";
      params.push(month);
    }
    
    if (project_id) {
      whereClause += ' AND project_id = ?';
      params.push(project_id);
    }
    
    // 总工单数
    const totalStmt = db.prepare(`SELECT COUNT(*) as total FROM tickets ${whereClause}`);
    const total = totalStmt.get(...params).total;
    
    // 已关闭工单数
    const closedStmt = db.prepare(`SELECT COUNT(*) as total FROM tickets ${whereClause} AND status = 'closed'`);
    const closed = closedStmt.get(...params).total;
    
    // 满意工单数
    const satisfiedStmt = db.prepare(`SELECT COUNT(*) as total FROM tickets ${whereClause} AND satisfaction_score >= 4`);
    const satisfied = satisfiedStmt.get(...params).total;
    
    // 计算 KPI
    if (total > 0) {
      kpiData.completion_rate.actual = parseFloat(((closed / total) * 100).toFixed(2));
      kpiData.completion_rate.status = kpiData.completion_rate.actual >= 85 ? '达标' : '未达标';
      
      if (closed > 0) {
        kpiData.satisfaction_rate.actual = parseFloat(((satisfied / closed) * 100).toFixed(2));
        kpiData.satisfaction_rate.status = kpiData.satisfaction_rate.actual >= 85 ? '达标' : '未达标';
      }
    }
    
    // 工单类型统计
    const typeStmt = db.prepare(`
      SELECT ticket_type, COUNT(*) as count 
      FROM tickets 
      ${whereClause}
      GROUP BY ticket_type
    `);
    const byType = typeStmt.all(...params);
    
    // 工单级别统计
    const levelStmt = db.prepare(`
      SELECT level, COUNT(*) as count 
      FROM tickets 
      ${whereClause}
      GROUP BY level
    `);
    const byLevel = levelStmt.all(...params);
    
    res.json({
      success: true,
      period: month || '全部',
      kpi: kpiData,
      ticket_stats: {
        total: total,
        by_type: byType.reduce((acc, item) => { acc[item.ticket_type] = item.count; return acc; }, {}),
        by_level: byLevel.reduce((acc, item) => { acc[item.level] = item.count; return acc; }, {})
      }
    });
    
  } catch (error) {
    console.error('获取 KPI 统计失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

// 7. 智能分类接口（AI 模型预留）
router.post('/ai/classify', (req, res) => {
  try {
    const { text, channel, emotion } = req.body;
    
    // TODO: 接入 AI 模型进行智能分类
    // 目前使用简单规则匹配
    
    const keywords = {
      complaint: ['投诉', '不满', '赔偿', '退还', '道歉', '举报'],
      injury: ['受伤', '摔伤', '碰撞', '医疗', '医院'],
      inquiry: ['咨询', '请问', '怎么', '哪里', '多少'],
      praise: ['感谢', '表扬', '满意', '优秀', '棒', '好']
    };
    
    let predicted_type = 'default';
    let max_matches = 0;
    
    for (const [type, words] of Object.entries(keywords)) {
      const matches = words.filter(word => text.includes(word)).length;
      if (matches > max_matches) {
        max_matches = matches;
        predicted_type = type;
      }
    }
    
    // 情感分析（简化版）
    let emotion_analysis = {
      score: 0.5,
      label: 'neutral'
    };
    
    if (emotion === 'angry' || emotion === 'dissatisfied') {
      emotion_analysis.score = 0.2;
      emotion_analysis.label = 'negative';
    } else if (emotion === 'happy' || emotion === 'satisfied') {
      emotion_analysis.score = 0.8;
      emotion_analysis.label = 'positive';
    }
    
    res.json({
      success: true,
      classification: {
        type: predicted_type,
        type_confidence: max_matches > 0 ? 0.7 + (max_matches * 0.1) : 0.5,
        level: predicted_type === 'complaint' ? 'level_1_normal' : 'default',
        level_confidence: 0.6,
        keywords: keywords[predicted_type] || [],
        emotion_analysis: emotion_analysis,
        suggested_department: predicted_type === 'complaint' ? '乐园经营部' : '客服中心'
      }
    });
    
  } catch (error) {
    console.error('智能分类失败:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

module.exports = router;
