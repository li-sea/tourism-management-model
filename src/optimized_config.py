#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文旅智能管理模型 - 优化后的配置和算法
基于欢乐谷和融创文旅城两大标杆企业架构优化

版本：v2.0
更新时间：2026-04-15
"""

# ==================== 一、优化后的业态分类 ====================

BUSINESS_TYPES = {
    'theme_park': {
        'name': '主题乐园',
        'subtypes': [
            '陆地主题乐园', '水上乐园', '冰雪乐园',
            '动漫 IP 主题乐园', '影视主题乐园',
            '科幻主题乐园', '历史文化主题乐园'
        ],
        'scale_levels': ['小型', '中型', '大型', '超大型'],
        'visitor_range': {
            '小型': (0, 50),      # 万
            '中型': (50, 200),
            '大型': (200, 500),
            '超大型': (500, 9999)
        }
    },
    'natural_scenic': {
        'name': '自然景区',
        'subtypes': [
            '山地型', '森林型', '湖泊型', '海滨型',
            '峡谷型', '溶洞型', '草原型'
        ],
    },
    'ancient_town': {
        'name': '古镇',
        'subtypes': [
            '历史文化古镇', '民俗风情古镇',
            '水乡古镇', '商贸古镇'
        ],
    },
    'museum': {
        'name': '历史博物馆',
        'subtypes': [
            '综合历史博物馆', '专题历史博物馆',
            '遗址类博物馆'
        ],
    },
    'aquarium': {
        'name': '海洋馆',
        'subtypes': [
            '海洋生物展示馆', '海洋剧场',
            '海底隧道', '海洋科普馆'
        ],
    },
    'zoo': {
        'name': '动物园',
        'subtypes': [
            '城市动物园', '野生动物园', '主题动物园'
        ],
    },
    'botanical_garden': {
        'name': '植物园',
        'subtypes': [
            '综合植物园', '专类植物园',
            '药用植物园', '观赏植物园'
        ],
    },
    'hot_spring': {
        'name': '温泉',
        'subtypes': [
            '自然温泉度假村', '温泉酒店',
            '温泉养生中心', '温泉水上乐园'
        ],
    },
    'rural_tourism': {
        'name': '乡村旅游',
        'subtypes': [
            '田园观光型', '农事体验型', '民俗文化型',
            '乡村民宿型', '采摘垂钓型'
        ],
    },
    'cultural_park': {
        'name': '文化创意产业园',
        'subtypes': [
            '艺术创作区', '设计研发区', '文化展示区',
            '创意孵化区', '商业配套区'
        ],
    },
    'themed_hotel': {
        'name': '主题酒店',
        'subtypes': [
            '动漫主题酒店', '影视主题酒店',
            '历史文化主题酒店', '自然景观主题酒店'
        ],
    },
    'cultural_performance': {
        'name': '文旅演艺',
        'subtypes': [
            '实景演艺', '剧场演艺',
            '互动体验式演艺', '沉浸式演艺'
        ],
    },
}

# ==================== 二、优化后的组织架构配置 ====================

# 基于欢乐谷和融创的最佳实践，融合两种架构优势
ORGANIZATION_STRUCTURE = {
    'theme_park': {
        'name': '主题乐园组织架构',
        'centers': {
            'operation_center': {
                'name': '运营中心',
                'departments': {
                    'park_management': {
                        'name': '公园管理部',
                        'rooms': ['运营管理室', '客服室', '安全管理室'],
                        'base_staff': 15,  # 基础编制
                    },
                    'visitor_service': {
                        'name': '游客服务部',
                        'rooms': ['检票室', '运行一室', '运行二室'],
                        'base_staff': 30,
                    },
                    'art_troupe': {
                        'name': '艺术团',  # 借鉴欢乐谷
                        'rooms': ['演艺管理室', '表演室', '舞美室', '灯光音响室'],
                        'base_staff': 40,
                    },
                    'water_park': {
                        'name': '水公园运营部',  # 借鉴欢乐谷
                        'rooms': ['综合业务组', '救生一组', '救生二组'],
                        'base_staff': 25,
                    },
                }
            },
            'support_center': {
                'name': '保障中心',
                'departments': {
                    'engineering': {
                        'name': '工程部',  # 借鉴融创细化
                        'rooms': ['设计室', '景观室', '电气室', '水暖室'],
                        'base_staff': 20,
                    },
                    'equipment': {
                        'name': '设备部',
                        'rooms': ['技术室', '维修室'],
                        'base_staff': 15,
                    },
                    'information': {
                        'name': '信息中心',
                        'rooms': ['数字运营组'],  # 借鉴融创
                        'base_staff': 8,
                    },
                }
            },
            'marketing_center': {
                'name': '营销中心',  # 借鉴融创
                'departments': {
                    'market': {
                        'name': '市场部',
                        'rooms': ['品牌管理室', '研究策划室', '市场拓展室'],
                        'base_staff': 10,
                    },
                    'business': {
                        'name': '经营部',
                        'rooms': ['综合管理室', '商品管理室', '餐饮管理室'],
                        'base_staff': 15,
                    },
                }
            },
            'management_center': {
                'name': '管理中心',
                'departments': {
                    'hr_admin': {
                        'name': '行政人事部',
                        'rooms': ['行政室', '文秘室', '招聘培训室', '薪酬绩效室'],
                        'base_staff': 10,
                    },
                    'finance': {
                        'name': '财务部',
                        'rooms': ['核算室', '预算室', '票务管理室', '仓库管理室'],
                        'base_staff': 12,
                    },
                }
            },
            'safety_committee': {
                'name': '安全管理委员会',  # 借鉴欢乐谷
                'level': '最高决策',
                'members': 5,
            },
        }
    },
}

# ==================== 三、优化后的岗位编制算法 ====================

def calculate_staffing(business_type, scale, operation_mode='double_shift', season='normal'):
    """
    优化后的岗位编制测算算法
    
    参数：
        business_type: 业态类型
        scale: 规模（小型/中型/大型/超大型）
        operation_mode: 运营模式（single_shift/double_shift/triple_shift）
        season: 季节（low/normal/high/holiday）
    
    返回：
        dict: 各部门编制详情
    """
    # 规模系数
    scale_coefficients = {
        '小型': 0.5,
        '中型': 1.0,
        '大型': 1.5,
        '超大型': 2.0,
    }
    
    # 班次系数（优化：更精确）
    shift_coefficients = {
        'single_shift': 1.0,
        'double_shift': 1.8,  # 原 1.8，保持
        'triple_shift': 2.6,  # 优化：从 2.5 调整为 2.6（考虑轮休）
    }
    
    # 季节系数（优化：更细致）
    season_coefficients = {
        'low': 0.6,      # 优化：从 0.7 调整为 0.6
        'normal': 1.0,
        'high': 1.4,     # 优化：从 1.3 调整为 1.4
        'holiday': 1.6,  # 优化：从 1.5 调整为 1.6
    }
    
    # 业态复杂度系数（新增）
    complexity_coefficients = {
        'theme_park': 1.2,        # 主题乐园复杂度高
        'natural_scenic': 0.8,    # 自然景区相对简单
        'ancient_town': 0.9,
        'museum': 0.7,
        'aquarium': 1.1,
        'zoo': 1.0,
        'botanical_garden': 0.8,
        'hot_spring': 1.0,
        'rural_tourism': 0.6,
        'cultural_park': 0.9,
        'themed_hotel': 1.1,
        'cultural_performance': 1.0,
    }
    
    # 计算综合系数
    scale_coef = scale_coefficients.get(scale, 1.0)
    shift_coef = shift_coefficients.get(operation_mode, 1.0)
    season_coef = season_coefficients.get(season, 1.0)
    complexity_coef = complexity_coefficients.get(business_type, 1.0)
    
    # 综合系数 = 规模 × 班次 × 季节 × 复杂度
    total_coefficient = scale_coef * shift_coef * season_coef * complexity_coef
    
    # 获取基础架构
    base_structure = ORGANIZATION_STRUCTURE.get(business_type, ORGANIZATION_STRUCTURE['theme_park'])
    
    # 计算各部门编制
    staffing_result = {
        'business_type': business_type,
        'scale': scale,
        'operation_mode': operation_mode,
        'season': season,
        'coefficients': {
            'scale': scale_coef,
            'shift': shift_coef,
            'season': season_coef,
            'complexity': complexity_coef,
            'total': total_coefficient,
        },
        'departments': {},
        'total_staff': 0,
    }
    
    # 遍历各部门计算编制
    for center_key, center_data in base_structure.get('centers', {}).items():
        if center_key == 'safety_committee':
            # 安委会特殊处理
            staffing_result['departments'][center_key] = {
                'name': center_data['name'],
                'staff': center_data['members'],
                'level': center_data['level'],
            }
            staffing_result['total_staff'] += center_data['members']
        else:
            center_staffing = {}
            for dept_key, dept_data in center_data.get('departments', {}).items():
                base_staff = dept_data.get('base_staff', 10)
                calculated_staff = int(base_staff * total_coefficient)
                
                center_staffing[dept_key] = {
                    'name': dept_data['name'],
                    'base_staff': base_staff,
                    'calculated_staff': calculated_staff,
                    'rooms': dept_data.get('rooms', []),
                }
                staffing_result['total_staff'] += calculated_staff
            
            staffing_result['departments'][center_key] = {
                'name': center_data['name'],
                'departments': center_staffing,
            }
    
    return staffing_result

# ==================== 四、优化后的 KPI 指标体系 ====================

KPI_INDICATORS = {
    'revenue': {
        'name': '收入指标',
        'indicators': {
            'ticket_revenue_rate': {
                'name': '门票收入完成率',
                'formula': '实际门票收入 ÷ 预算门票收入 × 100%',
                'target': '≥100%',
                'weight': 0.25,
            },
            'secondary_consumption_rate': {
                'name': '二消收入完成率',
                'formula': '实际二消收入 ÷ 预算二消收入 × 100%',
                'target': '≥100%',
                'weight': 0.20,
            },
            'per_capita_consumption': {
                'name': '人均消费',
                'formula': '总收入 ÷ 游客总数',
                'target': '≥150 元',
                'weight': 0.15,
            },
            'repeat_visit_rate': {
                'name': '复游率',
                'formula': '复游游客数 ÷ 总游客数 × 100%',
                'target': '≥20%',
                'weight': 0.10,
            },
        }
    },
    'cost': {
        'name': '成本指标',
        'indicators': {
            'labor_cost_rate': {
                'name': '人力成本率',
                'formula': '人力成本 ÷ 总收入 × 100%',
                'target': '≤35%',
                'weight': 0.20,
            },
            'energy_cost_rate': {
                'name': '能耗成本率',
                'formula': '能耗成本 ÷ 总收入 × 100%',
                'target': '≤10%',
                'weight': 0.15,
            },
            'maintenance_cost_rate': {
                'name': '维护成本率',
                'formula': '维护成本 ÷ 总收入 × 100%',
                'target': '≤8%',
                'weight': 0.15,
            },
            'marketing_cost_rate': {
                'name': '营销成本率',
                'formula': '营销成本 ÷ 总收入 × 100%',
                'target': '≤15%',
                'weight': 0.10,
            },
        }
    },
    'service': {
        'name': '服务指标',
        'indicators': {
            'visitor_satisfaction': {
                'name': '游客满意度',
                'formula': '满意游客数 ÷ 调查游客数 × 100%',
                'target': '≥90%',
                'weight': 0.30,
            },
            'complaint_resolution_rate': {
                'name': '投诉处理率',
                'formula': '已处理投诉数 ÷ 总投诉数 × 100%',
                'target': '100%',
                'weight': 0.25,
            },
            'complaint_satisfaction_rate': {
                'name': '投诉满意率',
                'formula': '满意投诉数 ÷ 已处理投诉数 × 100%',
                'target': '≥95%',
                'weight': 0.20,
            },
            'equipment_punctuality_rate': {
                'name': '设备准点率',
                'formula': '准点运行时间 ÷ 总运营时间 × 100%',
                'target': '≥99%',
                'weight': 0.15,
            },
        }
    },
    'safety': {
        'name': '安全指标',  # 借鉴欢乐谷，安全指标权重提升
        'indicators': {
            'safety_accident_rate': {
                'name': '安全事故率',
                'formula': '安全事故数 ÷ 游客总数 × 100%',
                'target': '= 0',
                'weight': 0.40,  # 权重提升
            },
            'safety_inspection_completion_rate': {
                'name': '安全检查完成率',
                'formula': '已完成检查数 ÷ 计划检查数 × 100%',
                'target': '100%',
                'weight': 0.25,
            },
            'emergency_drill_completion_rate': {
                'name': '应急演练完成率',
                'formula': '已完成演练数 ÷ 计划演练数 × 100%',
                'target': '100%',
                'weight': 0.20,
            },
            'safety_training_completion_rate': {
                'name': '安全培训完成率',
                'formula': '已完成培训数 ÷ 计划培训数 × 100%',
                'target': '100%',
                'weight': 0.15,
            },
        }
    },
}

# ==================== 五、优化后的管理架构生成算法 ====================

def generate_organization_structure(business_type, scale, customize=None):
    """
    优化后的管理架构生成算法
    
    参数：
        business_type: 业态类型
        scale: 规模
        customize: 自定义配置（可选）
    
    返回：
        dict: 完整的组织架构
    """
    base_structure = ORGANIZATION_STRUCTURE.get(business_type, ORGANIZATION_STRUCTURE['theme_park'])
    
    # 深度复制基础架构
    import copy
    structure = copy.deepcopy(base_structure)
    
    # 应用自定义配置
    if customize:
        for center_key, center_data in customize.get('centers', {}).items():
            if center_key in structure.get('centers', {}):
                for dept_key, dept_data in center_data.get('departments', {}).items():
                    if dept_key in structure['centers'][center_key].get('departments', {}):
                        # 合并自定义配置
                        structure['centers'][center_key]['departments'][dept_key].update(dept_data)
    
    # 根据规模调整
    scale_adjustments = {
        '小型': {'remove_centers': [], 'merge_departments': True},
        '中型': {'remove_centers': [], 'merge_departments': False},
        '大型': {'remove_centers': [], 'add_departments': True},
        '超大型': {'remove_centers': [], 'add_departments': True, 'split_rooms': True},
    }
    
    adjustment = scale_adjustments.get(scale, {})
    
    # 小型乐园合并部门
    if adjustment.get('merge_departments'):
        # 合并相近部门
        pass
    
    # 大型乐园增加部门
    if adjustment.get('add_departments'):
        # 增加专业化部门
        pass
    
    return structure

# ==================== 六、测试和验证 ====================

if __name__ == '__main__':
    # 测试编制测算
    print('=' * 60)
    print('文旅智能管理模型 - 优化后的配置和算法 v2.0')
    print('=' * 60)
    print()
    
    # 测试案例：中型主题乐园，双班制，平季
    result = calculate_staffing(
        business_type='theme_park',
        scale='中型',
        operation_mode='double_shift',
        season='normal'
    )
    
    print(f"业态：{result['business_type']}")
    print(f"规模：{result['scale']}")
    print(f"运营模式：{result['operation_mode']}")
    print(f"季节：{result['season']}")
    print()
    print("系数：")
    for key, value in result['coefficients'].items():
        print(f"  {key}: {value:.2f}")
    print()
    print("部门编制：")
    for center_key, center_data in result['departments'].items():
        print(f"  {center_data['name']}:")
        if 'departments' in center_data:
            for dept_key, dept_data in center_data['departments'].items():
                print(f"    - {dept_data['name']}: {dept_data['calculated_staff']}人")
        else:
            print(f"    编制：{center_data['staff']}人")
    print()
    print(f"总编制：{result['total_staff']}人")
    print()
    print('=' * 60)
