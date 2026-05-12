/**
 * 文旅智能管理模型 - 完整测试脚本
 * 测试日期：2026-04-26
 * 测试负责人：金融虾
 */

import { generateOrgStructure } from './src/services/org-generator.js';
import { generatePositionResponsibilities } from './src/services/position-generator.js';
import { generateStaffing } from './src/services/staffing-generator.js';
import { generateSOPs } from './src/services/sop-generator.js';
import { writeFileSync, mkdirSync, existsSync } from 'fs';
import { join } from 'path';

const OUTPUT_DIR = './test_results';
if (!existsSync(OUTPUT_DIR)) mkdirSync(OUTPUT_DIR, { recursive: true });

console.log("🧪 文旅智能管理模型 - 完整测试开始\n");
console.log("=" .repeat(60));

// 测试结果记录
const testResults = {
  date: new Date().toISOString(),
  appTests: [],
  algorithmTests: [],
  manualTests: [],
  issues: []
};

// 测试项目数据
const testProjects = [
  {
    name: "中型主题乐园",
    data: {
      projectName: "测试主题乐园",
      businessType: "THEME_PARK",
      scale: "medium",
      visitorCount: 150,
      investment: 50000,
      area: 500
    }
  },
  {
    name: "大型水世界",
    data: {
      projectName: "测试水世界",
      businessType: "WATER_PARK",
      scale: "large",
      visitorCount: 200,
      investment: 80000,
      area: 800
    }
  },
  {
    name: "小型雪世界",
    data: {
      projectName: "测试雪世界",
      businessType: "SNOW_PARK",
      scale: "small",
      visitorCount: 50,
      investment: 30000,
      area: 200
    }
  }
];

// 测试函数
function runTest(testName, testFn) {
  try {
    const result = testFn();
    testResults.algorithmTests.push({ name: testName, status: "PASS", result });
    console.log(`✅ ${testName}`);
    return result;
  } catch (error) {
    testResults.algorithmTests.push({ name: testName, status: "FAIL", error: error.message });
    testResults.issues.push({ test: testName, error: error.message, severity: "高" });
    console.log(`❌ ${testName}: ${error.message}`);
    return null;
  }
}

// 执行测试
console.log("\n📋 测试项目 1: 中型主题乐园\n");

const project1 = testProjects[0].data;

// 测试 1: 组织架构生成
console.log("1️⃣ 测试组织架构生成...");
const orgResult = runTest("组织架构生成", () => {
  const result = generateOrgStructure(project1);
  console.log(`   部门数：${result.departments?.length || 0}`);
  console.log(`   岗位数：${result.positions?.length || 0}`);
  
  // 验证标准
  const validations = {
    deptCount: result.departments?.length >= 5 && result.departments?.length <= 8,
    posCount: result.positions?.length >= 30 && result.positions?.length <= 50
  };
  
  console.log(`   验证：部门数${validations.deptCount ? '✅' : '❌'} 岗位数${validations.posCount ? '✅' : '❌'}`);
  return result;
});

// 测试 2: 岗位职责生成
if (orgResult?.positions?.length > 0) {
  console.log("\n2️⃣ 测试岗位职责生成...");
  const posResult = runTest("岗位职责生成", () => {
    const result = generatePositionResponsibilities({
      ...project1,
      orgStructure: orgResult
    });
    console.log(`   生成岗位数：${result.positions?.length || 0}`);
    
    if (result.positions?.length > 0) {
      const firstPos = result.positions[0];
      console.log(`   示例岗位：${firstPos.title}`);
      console.log(`   部分数：${firstPos.sections?.length || 0}`);
    }
    
    return result;
  });
  
  // 测试 3: 人员编制生成
  if (posResult) {
    console.log("\n3️⃣ 测试人员编制生成...");
    const staffResult = runTest("人员编制生成", () => {
      const result = generateStaffing(posResult, project1);
      console.log(`   总编制：${result.summary?.totalHeadcount || 0}人`);
      console.log(`   总成本：${result.summary?.totalCost || 0}元`);
      return result;
    });
    
    // 测试 4: SOP 生成
    if (staffResult) {
      console.log("\n4️⃣ 测试 SOP 生成...");
      runTest("SOP 生成", () => {
        const result = generateSOPs({
          ...project1,
          orgStructure: orgResult,
          responsibilities: posResult,
          staffing: staffResult
        });
        console.log(`   生成 SOP 数：${result?.length || 0}`);
        
        if (result?.length > 0) {
          console.log(`   示例 SOP: ${result[0].title || result[0].name || '未命名'}`);
        }
        
        return result;
      });
    }
  }
}

// 测试其他项目类型
console.log("\n" + "=".repeat(60));
console.log("\n📋 测试项目 2: 大型水世界\n");

const project2 = testProjects[1].data;
runTest("水世界组织架构", () => {
  const result = generateOrgStructure(project2);
  console.log(`   部门数：${result.departments?.length || 0}`);
  console.log(`   岗位数：${result.positions?.length || 0}`);
  return result;
});

console.log("\n" + "=".repeat(60));
console.log("\n📋 测试项目 3: 小型雪世界\n");

const project3 = testProjects[2].data;
runTest("雪世界组织架构", () => {
  const result = generateOrgStructure(project3);
  console.log(`   部门数：${result.departments?.length || 0}`);
  console.log(`   岗位数：${result.positions?.length || 0}`);
  return result;
});

// 生成测试报告
console.log("\n" + "=".repeat(60));
console.log("\n📊 生成测试报告...\n");

const passCount = testResults.algorithmTests.filter(t => t.status === "PASS").length;
const failCount = testResults.algorithmTests.filter(t => t.status === "FAIL").length;
const totalCount = testResults.algorithmTests.length;

const report = `# 文旅智能管理模型 - 测试报告

**测试日期：** ${testResults.date}
**测试负责人：** 金融虾

## 测试摘要

| 项目 | 数量 |
|------|------|
| 总测试数 | ${totalCount} |
| 通过 | ${passCount} |
| 失败 | ${failCount} |
| 通过率 | ${totalCount > 0 ? ((passCount/totalCount)*100).toFixed(1) : 0}% |

## 测试结果

${testResults.algorithmTests.map(t => `### ${t.status === 'PASS' ? '✅' : '❌'} ${t.name}
- 状态：${t.status}
${t.error ? `- 错误：${t.error}` : ''}
`).join('\n')}

## 问题清单

${testResults.issues.length > 0 ? testResults.issues.map((issue, idx) => `| ${idx+1} | ${issue.test} | ${issue.error} | ${issue.severity} | 待修复 |`).join('\n') : '暂无问题'}

## 建议

1. 修复失败的测试用例
2. 增加更多边界条件测试
3. 完善错误处理机制
4. 优化生成算法的准确性
`;

writeFileSync(join(OUTPUT_DIR, '测试报告.md'), report);
console.log("✅ 测试报告已保存：test_results/测试报告.md");

// 打印总结
console.log("\n" + "=".repeat(60));
console.log("\n📋 测试总结：\n");
console.log(`总测试数：${totalCount}`);
console.log(`通过：${passCount}`);
console.log(`失败：${failCount}`);
console.log(`通过率：${totalCount > 0 ? ((passCount/totalCount)*100).toFixed(1) : 0}%`);

if (testResults.issues.length > 0) {
  console.log(`\n问题数：${testResults.issues.length}`);
  testResults.issues.forEach((issue, idx) => {
    console.log(`  ${idx+1}. ${issue.test}: ${issue.error}`);
  });
}

console.log("\n" + "=".repeat(60));
console.log("\n✅ 测试完成！\n");
