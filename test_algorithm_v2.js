/**
 * 算法测试脚本 v2 - 修复参数传递
 */

import { generateOrgStructure } from './src/services/org-generator.js';
import { generatePositionResponsibilities } from './src/services/position-generator.js';
import { generateStaffing } from './src/services/staffing-generator.js';
import { generateSOPs } from './src/services/sop-generator.js';
import { writeFileSync, mkdirSync, existsSync } from 'fs';
import { join } from 'path';
import fs from 'fs';

const OUTPUT_DIR = './test_output';
if (!existsSync(OUTPUT_DIR)) mkdirSync(OUTPUT_DIR, { recursive: true });

console.log("🧪 开始算法测试...\n");

// 测试案例：中型主题乐园
const testProject = {
  projectName: "测试主题乐园",
  businessType: "THEME_PARK",
  scale: "medium",
  visitorCount: 150, // 万年游客量
  investment: 50000, // 万元
  area: 500, // 亩
  operatingHours: "standard",
  peakSeasonFactor: 1.2
};

console.log("📋 测试项目信息：");
console.log(`  项目名称：${testProject.projectName}`);
console.log(`  业态类型：${testProject.businessType}`);
console.log(`  规模：${testProject.scale}`);
console.log(`  年游客量：${testProject.visitorCount}万`);
console.log(`  投资：${testProject.investment}万元`);
console.log(`  面积：${testProject.area}亩`);
console.log("\n" + "=".repeat(60) + "\n");

try {
  // 1. 生成组织架构
  console.log("1️⃣ 生成组织架构...");
  const orgStructure = generateOrgStructure(testProject);
  console.log(`✅ 生成部门数：${orgStructure.departments?.length || 0}`);
  console.log(`✅ 生成岗位数：${orgStructure.positions?.length || 0}`);
  
  if (orgStructure.departments) {
    console.log("\n部门列表：");
    orgStructure.departments.forEach((dept, idx) => {
      console.log(`  ${idx + 1}. ${dept.name}（${dept.level}级部门）`);
    });
  }
  
  if (orgStructure.positions && orgStructure.positions.length > 0) {
    console.log("\n岗位示例（前 10 个）：");
    orgStructure.positions.slice(0, 10).forEach((pos, idx) => {
      console.log(`  ${idx + 1}. ${pos.name} - ${pos.department}`);
    });
  }
  
  // 保存组织架构
  const orgMd = `# ${testProject.projectName} - 组织架构\n\n## 基本信息\n\n- 业态类型：${testProject.businessType}\n- 规模：${testProject.scale}\n- 年游客量：${testProject.visitorCount}万人次\n- 投资：${testProject.investment}万元\n- 面积：${testProject.area}亩\n\n## 部门设置（${orgStructure.departments?.length || 0}个）\n\n| 序号 | 部门名称 | 级别 |\n|------|----------|------|\n${orgStructure.departments?.map((d, i) => `| ${i+1} | ${d.name} | ${d.level}级 |`).join('\n') || ''}\n\n## 岗位列表（${orgStructure.positions?.length || 0}个）\n\n| 序号 | 岗位名称 | 所属部门 |\n|------|----------|----------|\n${orgStructure.positions?.slice(0, 20).map((p, i) => `| ${i+1} | ${p.name} | ${p.department} |`).join('\n') || ''}`;
  
  writeFileSync(join(OUTPUT_DIR, '组织架构.md'), orgMd);
  console.log("📄 已保存：组织架构.md\n");
  
  // 2. 生成岗位职责（如果有岗位）
  if (orgStructure.positions && orgStructure.positions.length > 0) {
    console.log("2️⃣ 生成岗位职责...");
    const responsibilities = generatePositionResponsibilities({
      ...testProject,
      orgStructure: orgStructure
    });
    
    console.log(`✅ 生成岗位数：${responsibilities.positions?.length || 0}`);
    
    if (responsibilities.positions && responsibilities.positions.length > 0) {
      console.log("\n岗位示例：");
      responsibilities.positions.slice(0, 5).forEach((pos, idx) => {
        const sections = pos.sections?.length || 0;
        console.log(`  ${idx + 1}. ${pos.title} - ${sections}个部分`);
      });
      
      // 保存第一个岗位详情
      const firstPos = responsibilities.positions[0];
      const posMd = `# ${firstPos.title}\n\n## 岗位职责\n\n${firstPos.content || '暂无内容'}`;
      writeFileSync(join(OUTPUT_DIR, '岗位职责样例.md'), posMd);
      console.log("📄 已保存：岗位职责样例.md\n");
    }
    
    // 3. 生成人员编制
    console.log("3️⃣ 生成人员编制...");
    const staffing = generateStaffing(responsibilities, testProject);
    console.log(`✅ 总编制人数：${staffing.summary?.totalHeadcount || 0}`);
    
    if (staffing.departments) {
      console.log("\n部门编制：");
      staffing.departments.forEach(dept => {
        console.log(`  ${dept.departmentName}: ${dept.headcount}人`);
      });
    }
    
    // 保存人员编制
    const staffingMd = `# 人员编制方案\n\n## 汇总\n\n- 总编制：${staffing.summary?.totalHeadcount || 0}人\n- 总成本：${staffing.summary?.totalCost || 0}元\n\n## 部门编制\n\n| 部门 | 编制人数 |\n|------|----------|\n${staffing.departments?.map(d => `| ${d.departmentName} | ${d.headcount}人 |`).join('\n') || ''}`;
    
    writeFileSync(join(OUTPUT_DIR, '人员编制.md'), staffingMd);
    console.log("📄 已保存：人员编制.md\n");
    
    // 4. 生成 SOP
    console.log("4️⃣ 生成 SOP...");
    const sops = generateSOPs({
      ...testProject,
      orgStructure: orgStructure,
      responsibilities: responsibilities,
      staffing: staffing
    });
    
    console.log(`✅ 生成 SOP 数量：${sops?.length || 0}`);
    
    if (sops && sops.length > 0) {
      console.log("\nSOP 列表（前 10 个）：");
      sops.slice(0, 10).forEach((sop, idx) => {
        console.log(`  ${idx + 1}. ${sop.title || sop.name || '未命名'}`);
      });
      
      // 保存第一个 SOP
      const firstSop = sops[0];
      const sopMd = `# ${firstSop.title || 'SOP 文档'}\n\n${JSON.stringify(firstSop, null, 2)}`;
      writeFileSync(join(OUTPUT_DIR, 'SOP 样例.md'), sopMd);
      console.log("📄 已保存：SOP 样例.md");
    }
  } else {
    console.log("⚠️  未生成岗位，跳过后续步骤\n");
  }
  
  console.log("\n" + "=".repeat(60));
  console.log("✅ 算法测试完成！\n");
  
  // 5. 知识库检查
  console.log("🔍 知识库检查...\n");
  
  const knowledgeBaseDir = './knowledge_base';
  const requiredFiles = [
    '01-国家标准与行业标准/文旅行业 SOP 国标与行业标准全集.md',
    '02-企业管理最佳实践/华侨城/连锁标准化运营体系.md',
    '02-企业管理最佳实践/万达/成本管控与安全红线制度.md',
    '02-企业管理最佳实践/融创/岗位 SOP 标准全集.md',
    '02-企业管理最佳实践/欢乐谷/节庆活动与应急管理.md',
    '02-企业管理最佳实践/方特/全产业链运营体系.md',
    '02-企业管理最佳实践/海昌/海洋主题运营体系.md',
    '02-企业管理最佳实践/长隆/综合度假区运营体系.md'
  ];
  
  let missingCount = 0;
  console.log("📚 企业最佳实践：");
  for (const file of requiredFiles) {
    const fullPath = join(knowledgeBaseDir, file);
    const fileName = file.split('/').pop();
    if (fs.existsSync(fullPath)) {
      const stats = fs.statSync(fullPath);
      const sizeKB = (stats.size / 1024).toFixed(1);
      console.log(`  ✅ ${fileName} - ${sizeKB}KB`);
    } else {
      console.log(`  ❌ ${fileName} - 缺失`);
      missingCount++;
    }
  }
  
  // 检查 data 目录
  console.log("\n📊 资料库检查：");
  const dataChecks = [
    './data/主题乐园',
    './data/管理制度',
    './data/SOP 流程',
    './data/岗位职责',
    './data/应急预案',
    './data/批量吸收资料/济南融创乐园文件',
    './data/批量吸收资料/PDF 文档',
    './data/重庆融创资料'
  ];
  
  for (const dir of dataChecks) {
    if (fs.existsSync(dir)) {
      const files = fs.readdirSync(dir);
      console.log(`  ✅ ${dir.replace('./data/', '')} - ${files.length}个文件`);
    } else {
      console.log(`  ❌ ${dir.replace('./data/', '')} - 不存在`);
    }
  }
  
  // 总结
  console.log("\n" + "=".repeat(60));
  console.log("📋 缺失资料分析：\n");
  
  if (missingCount === 0) {
    console.log("✅ 知识库文件完整！\n");
  } else {
    console.log(`⚠️  缺失 ${missingCount} 个知识库文件\n`);
  }
  
  console.log("💡 建议补充的资料：\n");
  console.log("  1. 重庆融创多业态运营数据 → 增强多业态协同算法");
  console.log("  2. 五洲团 ISO9000 职务说明书 → 增强岗位职责生成质量");
  console.log("  3. 百度文库 SOP 标准文档 → 增强 SOP 标准化程度");
  console.log("  4. 济南融创剩余 40% 文件 → 完善 SOP 流程库");
  console.log("  5. 智慧景区/文旅科技案例 → 增强现代化管理内容");
  console.log("  6. 国外案例（迪士尼/环球影城）→ 增强国际化视野");
  console.log("\n" + "=".repeat(60) + "\n");
  
} catch (error) {
  console.error("❌ 测试失败：", error.message);
  console.error("\n错误堆栈：");
  console.error(error.stack);
}
