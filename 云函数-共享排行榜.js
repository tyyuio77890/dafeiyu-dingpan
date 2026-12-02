// 大飞鱼盯盘 · 共享排行榜云函数（腾讯云 SCF · Web函数 · Node.js 16+ · 无需数据库）
// 部署步骤：
// 1. 腾讯云控制台 → 云函数 SCF → 新建 → Web函数 → Node.js 16.13 → 把本文件内容粘贴为 index.js
// 2. 触发管理里开启 CORS（或保留下面代码自带的跨域头），拿到公网访问地址
// 3. 游戏内：用户中心 → "联网排行榜地址" 粘贴该地址 → 所有玩家自动实时同榜
// 说明：榜单存函数实例内存，长期无请求被回收后会清空；如需持久化可把 board 换存 COS/Redis。
let board = [];
function cmp(a, b) { return (b.s - a.s) || (b.l - a.l) || (b.d - a.d) || (a.t - b.t); }
exports.main_handler = async (event) => {
  const headers = {
    'Content-Type': 'application/json',
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': 'GET,PUT,POST,OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type'
  };
  const method = (event.httpMethod || event.requestContext?.http?.method || 'GET').toUpperCase();
  if (method === 'OPTIONS') return { statusCode: 204, headers, body: '' };
  if (method === 'GET') return { statusCode: 200, headers, body: JSON.stringify({ board }) };
  if (method === 'PUT' || method === 'POST') {
    try {
      const j = JSON.parse(event.body || '{}');
      const list = Array.isArray(j) ? j : (j.board || []);
      board = list.filter(e => e && typeof e.n === 'string' && typeof e.s === 'number')
                  .sort(cmp).slice(0, 100);
    } catch (e) {}
    return { statusCode: 200, headers, body: JSON.stringify({ board }) };
  }
  return { statusCode: 405, headers, body: '{}' };
};
