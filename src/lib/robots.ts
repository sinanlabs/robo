import D from '../data/robots.json';
import EN from '../data/robots_en.json';
export const DATA = D as any;
export const ROBOTS = D.robots as any[];
export const TASKS = D.tasks as any[];
export const byId = (id: string) => ROBOTS.find((r) => r.id === id);
export const FORMS: Record<string, { zh: string; tip: string }> = {
  biped: { zh: '双足人形', tip: '两条腿走路' }, wheeled: { zh: '轮式双臂', tip: '轮子底盘加两只手' },
  arm: { zh: '机械臂', tip: '固定在桌面或台座上' }, dog: { zh: '四足机器狗', tip: '含轮足' },
};
export const wan = (v: number | null | undefined) => v == null ? '—' : (v < 1e5 ? Math.round(v / 100) / 100 : Math.round(v / 1000) / 10) + ' 万';
export const wanx = (v: number) => Math.round(v / 100) / 100 + ' 万';   // 表格和提示框用：保留到百元
export const live = (r: any) => (r.models || []).filter((m: any) => m.days != null && m.days <= 180).length;
export const ym = (s: string) => s.replace('-', ' 年 ').replace(/ 年 0/, ' 年 ') + (s.includes('-') ? ' 月' : ' 年');
export const host = (u: string) => { const h = new URL(u).hostname.replace(/^www\./, ''); return h === 'ccgp.gov.cn' ? '中国政府采购网' : h === 'ggzy.gov.cn' ? '全国公共资源交易平台' : h; };
// 公告里能看到价差的那些：剔除高出同款中位两倍的记录
export const clean = (r: any) => r.deals.filter((d: any) => !d.bundle);

// —— 中英两版共用：kit(lang) 给出对应语言的数据和格式。英文词条在 scripts/robots_en.py ——
const FORMS_EN: typeof FORMS = {
  biped: { zh: 'Two-legged humanoid', tip: 'walks on two legs' }, wheeled: { zh: 'Wheeled dual-arm', tip: 'two arms on a wheeled base' },
  arm: { zh: 'Robot arm', tip: 'fixed to a table or stand' }, dog: { zh: 'Robot dog', tip: 'wheel-legged included' },
};
const tr = (x: any): any => typeof x === 'string' ? ((EN as any)[x] ?? x) : Array.isArray(x) ? x.map(tr) : x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).map(([k, v]) => [k, tr(v)])) : x;
let E: any;
const MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
export function kit(lang: string) {
  const short = (n: string) => n.replace(/\s*[（(].*/, '');
  if (lang !== 'en') return { en: false, DATA, ROBOTS, TASKS, FORMS, byId, wan, wanx, ym, host, short, H: (p: string) => p, D: (s: string) => s };
  E ??= tr(D); const R = E.robots as any[];
  return {
    en: true, DATA: E, ROBOTS: R, TASKS: E.tasks as any[], FORMS: FORMS_EN, byId: (id: string) => R.find((r) => r.id === id), short,
    wan: (v: number | null | undefined) => v == null ? '—' : v >= 1e6 ? '¥' + (v / 1e6).toFixed(2) + 'M' : '¥' + (v < 1e5 ? Math.round(v / 100) / 10 : Math.round(v / 1000)) + 'k',
    wanx: (v: number) => '¥' + Math.round(v).toLocaleString('en-US'),
    ym: (s: string) => s.includes('-') ? MON[+s.split('-')[1] - 1] + ' ' + s.split('-')[0] : s,
    host: (u: string) => new URL(u).hostname.replace(/^www\./, ''),
    H: (p: string) => '/en' + p, D: tr as (s: string) => string,
  };
}
