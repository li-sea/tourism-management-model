/**
 * 算法测试脚本
 * 测试当前算法生成能力，识别缺失资料
 */

import { generateOrgStructure } from './src/services/org-generator.js';
import { generatePositionResponsibilities } from './src/services/position-generator.js';
import { generateStaffing } from './src/services/staffing-generator.js';
import { generateSOPs } from './src/services/sop-generator.js';
import { BUSINESS_TYPES, SCALE_DEFINITIONS } from './src/models/business-types.js';
import { writeFileSync, mkdirSync, existsSync, readFileSync as readFile } from 'fs';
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
  area: 500 // 亩
};

console.log("📋 测试项目信息：");
console.log(JSON.stringify(testProject, null, 2));
console.log("\n" + "=".repeat(60) + "\n");

try {
  // 1. 测试组织架构生成
  console.log("1️⃣ 测试组织架构生成...");
  const orgStructure = generateOrgStructure(testProject);
  console.log(`✅ 生成部门数：${orgStructure.departments?.length || 0}`);
  console.log(`✅ 生成岗位数：${orgStructure.positions?.length || 0}`);
  
  if (orgStructure.departments) {
    console.log("\n部门列表：");
    orgStructure.departments.forEach((dept, idx) => {
      console.log(`  ${idx + 1}. ${dept.name}`);
    });
  }
  
  writeFileSync(
    join(OUTPUT_DIR, '组织架构.md'),
    `# ${testProject.projectName} - 组织架构\n\n## 部门设置\n\n${JSON.stringify(orgStructure.departments || [], null, 2)}\n\n## 岗位列表\n\n${JSON.stringify(orgStructure.positions || [], null, 2)}`
  );
  console.log("📄 已保存：组织架构.md\n");
  
  // 2. 测试岗位职责生成
  console.log("2️⃣ 测试岗位职责生成...");
  const positions = orgStructure.positions || [];
  const positionDetails = [];
  
  for (const pos of positions.slice(0, 5)) { // 测试前 5 个岗位
    const detail = generatePositionResponsibilities({
      ...testProject,
      positionName: pos.name,
      department: pos.department
    });
    positionDetails.push(detail);
    console.log(`  ✅ ${pos.name} - ${detail?.sections?.length || 0} 个部分`);
  }
  
  writeFileSync(
    join(OUTPUT_DIR, '岗位职责样例.md'),
    `# 岗位职责样例\n\n${positionDetails.map(p => `## ${p.positionName}\n\n${p.content || JSON.stringify(p)}`).join('\n\n')}`
  );
  console.log("📄 已保存：岗位职责样例.md\n");
  
  // 3. 测试人员编制生成
  console.log("3️⃣ 测试人员编制生成...");
  const staffing = generateStaffing({
    ...testProject,
    orgStructure: orgStructure
  });
  console.log(`✅ 总编制人数：${staffing.totalStaff || 0}`);
  console.log(`✅ 部门编制：${Object.keys(staffing.byDepartment || {}).length} 个`);
  
  if (staffing.byDepartment) {
    console.log("\n部门编制详情：");
    Object.entries(staffing.byDepartment).forEach(([dept, count]) => {
      console.log(`  ${dept}: ${count}人`);
    });
  }
  
  writeFileSync(
    join(OUTPUT_DIR, '人员编制.md'),
    `# 人员编制\n\n总编制：${staffing.totalStaff || 0}人\n\n## 部门编制\n\n${JSON.stringify(staffing.byDepartment || {}, null, 2)}`
  );
  console.log("📄 已保存：人员编制.md\n");
  
  // 4. 测试 SOP 生成
  console.log("4️⃣ 测试 SOP 生成...");
  const sops = generateSOPs({
    ...testProject,
    orgStructure: orgStructure,
    staffing: staffing
  });
  console.log(`✅ 生成 SOP 数量：${sops?.length || 0}`);
  
  if (sops && sops.length > 0) {
    console.log("\nSOP 列表（前 10 个）：");
    sops.slice(0, 10).forEach((sop, idx) => {
      console.log(`  ${idx + 1}. ${sop.title || sop.name || '未命名'}`);
    });
    
    // 保存第一个 SOP 样例
    const firstSop = sops[0];
    writeFileSync(
      join(OUTPUT_DIR, 'SOP 样例.md'),
      `# SOP 样例\n\n## ${firstSop.title || firstSop.name}\n\n${JSON.stringify(firstSop, null, 2)}`
    );
    console.log("📄 已保存：SOP 样例.md");
  }
  
  console.log("\n" + "=".repeat(60));
  console.log("✅ 算法测试完成！\n");
  
  // 5. 分析缺失资料
  console.log("🔍 分析缺失资料...\n");
  
  const missingData = [];
  
  // 检查知识库
  const knowledgeBaseDir = './knowledge_base';
  const requiredKnowledge = [
    '01-国家标准与行业标准/文旅行业 SOP 国标与行业标准全集.md',
    '02-企业管理最佳实践/华侨城/连锁标准化运营体系.md',
    '02-企业管理最佳实践/万达/成本管控与安全红线制度.md',
    '02-企业管理最佳实践/融创/岗位 SOP 标准全集.md',
    '02-企业管理最佳实践/欢乐谷/节庆活动与应急管理.md'
  ];
  
  const fileExists = fs.existsSync;
  
  console.log("📚 知识库检查：");
  for (const file of requiredKnowledge) {
    const fullPath = join(knowledgeBaseDir, file);
    if (fileExists(fullPath)) {
      const content = readFile(fullPath, 'utf-8');
      console.log(`  ✅ ${file.split('/')[2] || file} - ${content.length.toLocaleString()}字符`);
    } else {
      console.log(`  ❌ ${file} - 缺失`);
      missingData.push(file);
    }
  }
  
  // 检查 data 目录吸收情况
  console.log("\n📊 资料吸收检查：");
  const dataDirs = [
    './data/主题乐园',
    './data/管理制度',
    './data/SOP 流程',
    './data/岗位职责',
    './data/应急预案'
  ];
  
  for (const dir of dataDirs) {
    if (fileExists(dir)) {
      const files = readdirSync(dir);
      console.log(`  ✅ ${dir} - ${files.length}个文件`);
    } else {
      console.log(`  ❌ ${dir} - 目录不存在`);
      missingData.push(dir);
    }
  }
  
  // 总结缺失
  console.log("\n" + "=".repeat(60));
  console.log("📋 缺失资料总结：\n");
  
  if (missingData.length === 0) {
    console.log("✅ 暂无明显缺失！知识库和资料库完整。\n");
  } else {
    console.log(`发现 ${missingData.length} 处缺失：\n`);
    missingData.forEach((item, idx) => {
      console.log(`  ${idx + 1}. ${item}`);
    });
    console.log();
  }
  
  // 建议
  console.log("💡 建议补充的资料：\n");
  console.log("  1. 重庆融创多业态运营数据 → 增强多业态项目算法");
  console.log("  2. 五洲团 ISO9000 职务说明书 → 增强岗位职责生成");
  console.log("  3. 百度文库 SOP 标准文档 → 增强 SOP 生成质量");
  console.log("  4. 国外案例（迪士尼/环球影城）→ 增强国际化标准");
  console.log("  5. 智慧景区/文旅科技资料 → 增强现代化管理内容");
  console.log();
  
} catch (error) {
  console.error("❌ 测试失败：", error.message);
  console.error(error.stack);
}
