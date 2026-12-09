import { readFileSync, writeFileSync } from 'node:fs';
import { createHighlighter } from 'shiki';

const themeDir = process.argv[2];
const outDir = process.argv[3];

const code = `import { useState } from 'react';
import { Button, Card, Typography } from '@wso2/oxygen-ui';

interface Project {
  id: string;
  name: string;
  deployments: number;
}

const MAX_RETRIES = 3;

/** Lists projects and redeploys the selected one. */
export function ProjectList({ projects }: { projects: Project[] }) {
  const [selected, setSelected] = useState<Project | null>(null);

  async function redeploy(project: Project, attempt = 1): Promise<void> {
    try {
      await fetch(\`/api/projects/\${project.id}/deploy\`, { method: 'POST' });
    } catch (error) {
      if (attempt < MAX_RETRIES) return redeploy(project, attempt + 1);
      console.error('Deploy failed', error);
    }
  }

  return (
    <Card variant="outlined">
      {projects.map((p) => (
        <Typography key={p.id} onClick={() => setSelected(p)}>
          {p.name} · {p.deployments} deployments
        </Typography>
      ))}
      <Button variant="contained" disabled={!selected}>
        Redeploy
      </Button>
    </Card>
  );
}`;

const files = ['src', 'components', 'ProjectList.tsx', 'Sidebar.tsx', 'theme.ts', 'App.tsx', 'main.tsx', 'package.json', 'README.md'];

for (const mode of ['dark', 'light']) {
  const theme = JSON.parse(readFileSync(`${themeDir}/oxygen-${mode}-color-theme.json`, 'utf8'));
  const c = theme.colors;
  const hl = await createHighlighter({ themes: [theme], langs: ['tsx'] });
  const { tokens } = hl.codeToTokens(code, { lang: 'tsx', theme: theme.name });
  const active = 13;
  const lines = tokens.map((line, i) => {
    const spans = line.map((t) => {
      const style = `color:${t.color}${t.fontStyle & 1 ? ';font-style:italic' : ''}${t.fontStyle & 2 ? ';font-weight:600' : ''}`;
      return `<span style="${style}">${t.content.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</span>`;
    }).join('');
    const n = i + 1;
    return `<div class="ln${n === active ? ' cur' : ''}"><span class="num${n === active ? ' act' : ''}">${n}</span><span class="code">${spans || ' '}</span></div>`;
  }).join('');

  const tree = files.map((f, i) => {
    const depth = i === 0 ? 0 : i === 1 ? 1 : i < 4 ? 2 : 1;
    const isDir = i < 2;
    const sel = f === 'ProjectList.tsx';
    const git = f === 'Sidebar.tsx' ? c['gitDecoration.modifiedResourceForeground'] : f === 'theme.ts' ? c['gitDecoration.untrackedResourceForeground'] : null;
    return `<div class="row${sel ? ' sel' : ''}" style="padding-left:${12 + depth * 12}px;${git ? `color:${git}` : ''}">${isDir ? '⌄ ' : '&nbsp;&nbsp;'}${f}${git ? `<span style="float:right;padding-right:12px">${f === 'theme.ts' ? 'U' : 'M'}</span>` : ''}</div>`;
  }).join('');

  const html = `<!doctype html><html><head><meta charset="utf-8"><style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: 1280px; height: 800px; overflow: hidden; font: 13px -apple-system, 'Segoe UI', sans-serif; background: ${c['editor.background']}; color: ${c['foreground']}; }
.win { display: grid; grid-template-rows: 34px 1fr 24px; height: 100%; }
.title { background: ${c['titleBar.activeBackground']}; color: ${c['titleBar.activeForeground']}; border-bottom: 1px solid ${c['titleBar.border']}; display: flex; align-items: center; justify-content: center; position: relative; font-size: 12px; }
.dots { position: absolute; left: 14px; display: flex; gap: 8px; }
.dots i { width: 12px; height: 12px; border-radius: 50%; display: block; }
.main { display: grid; grid-template-columns: 48px 240px 1fr; min-height: 0; }
.act-bar { background: ${c['activityBar.background']}; border-right: 1px solid ${c['activityBar.border']}; display: flex; flex-direction: column; align-items: center; padding-top: 8px; gap: 6px; }
.ico { width: 48px; height: 44px; display: flex; align-items: center; justify-content: center; color: ${c['activityBar.inactiveForeground']}; position: relative; }
.ico.on { color: ${c['activityBar.foreground']}; border-left: 2px solid ${c['activityBar.activeBorder']}; }
.ico svg { width: 22px; height: 22px; }
.badge { position: absolute; right: 8px; bottom: 6px; background: ${c['activityBarBadge.background']}; color: ${c['activityBarBadge.foreground']}; font-size: 9px; border-radius: 8px; padding: 1px 5px; font-weight: 600; }
.side { background: ${c['sideBar.background']}; border-right: 1px solid ${c['sideBar.border']}; color: ${c['sideBar.foreground']}; }
.side h4 { font-size: 11px; font-weight: 600; letter-spacing: .5px; padding: 10px 20px; color: ${c['sideBarTitle.foreground']}; }
.side h5 { font-size: 11px; font-weight: 700; padding: 4px 12px; color: ${c['sideBarSectionHeader.foreground']}; border-top: 1px solid ${c['sideBarSectionHeader.border']}; }
.row { line-height: 22px; white-space: nowrap; }
.row.sel { background: ${c['list.activeSelectionBackground']}; color: ${c['list.activeSelectionForeground']}; outline: 1px solid ${c['list.focusOutline']}; outline-offset: -1px; }
.ed { display: grid; grid-template-rows: 35px 22px 1fr 150px; min-width: 0; min-height: 0; }
.tabs { background: ${c['editorGroupHeader.tabsBackground']}; border-bottom: 1px solid ${c['editorGroupHeader.tabsBorder']}; display: flex; }
.tab { padding: 0 16px; display: flex; align-items: center; background: ${c['tab.inactiveBackground']}; color: ${c['tab.inactiveForeground']}; border-right: 1px solid ${c['tab.border']}; }
.tab.on { background: ${c['tab.activeBackground']}; color: ${c['tab.activeForeground']}; box-shadow: inset 0 1px 0 ${c['tab.activeBorderTop']}; margin-bottom: -1px; }
.crumbs { padding: 0 16px; font-size: 12px; color: ${c['descriptionForeground']}; display: flex; align-items: center; background: ${c['editor.background']}; }
.code-area { background: ${c['editor.background']}; font: 13px/19px 'SF Mono', Menlo, monospace; padding-top: 4px; overflow: hidden; }
.ln { display: flex; white-space: pre; }
.ln.cur { background: ${c['editor.lineHighlightBackground']}; }
.num { width: 56px; text-align: right; padding-right: 22px; color: ${c['editorLineNumber.foreground']}; flex: none; }
.num.act { color: ${c['editorLineNumber.activeForeground']}; }
.cursor { border-left: 2px solid ${c['editorCursor.foreground']}; }
.panel { background: ${c['panel.background']}; border-top: 1px solid ${c['panel.border']}; font: 12px/18px 'SF Mono', Menlo, monospace; color: ${c['terminal.foreground']}; }
.ptabs { display: flex; gap: 20px; padding: 6px 16px 0; font: 11px -apple-system, sans-serif; letter-spacing: .4px; }
.ptabs span { padding-bottom: 5px; color: ${c['panelTitle.inactiveForeground']}; }
.ptabs .on { color: ${c['panelTitle.activeForeground']}; border-bottom: 1px solid ${c['panelTitle.activeBorder']}; }
.term { padding: 8px 16px; }
.status { background: ${c['statusBar.background']}; color: ${c['statusBar.foreground']}; border-top: 1px solid ${c['statusBar.border']}; display: flex; align-items: center; font-size: 12px; }
.status .remote { background: ${c['statusBarItem.remoteBackground']}; color: ${c['statusBarItem.remoteForeground']}; height: 100%; padding: 0 10px; display: flex; align-items: center; }
.status span { padding: 0 10px; }
</style></head><body><div class="win">
<div class="title"><div class="dots"><i style="background:#FF5F57"></i><i style="background:#FEBC2E"></i><i style="background:#28C840"></i></div>ProjectList.tsx — choreo-console</div>
<div class="main">
  <div class="act-bar">
    <div class="ico on"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg></div>
    <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg></div>
    <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="8" r="2.5"/><path d="M6 8.5v7M18 10.5c0 4-6 3-11 6"/></svg><span class="badge">2</span></div>
    <div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/></svg></div>
  </div>
  <div class="side"><h4>EXPLORER</h4><h5>⌄ CHOREO-CONSOLE</h5>${tree}</div>
  <div class="ed">
    <div class="tabs"><div class="tab on">ProjectList.tsx</div><div class="tab">Sidebar.tsx</div><div class="tab">theme.ts</div></div>
    <div class="crumbs">src › components › ProjectList.tsx › ProjectList</div>
    <div class="code-area">${lines}</div>
    <div class="panel"><div class="ptabs"><span>PROBLEMS</span><span>OUTPUT</span><span class="on">TERMINAL</span></div>
      <div class="term"><span style="color:${c['gitDecoration.addedResourceForeground']}">➜</span> <span style="color:${c['textLink.foreground']}">choreo-console</span> pnpm build<br>
      <span style="color:${c['descriptionForeground']}">vite v6.0.0 building for production...</span><br>
      <span style="color:${c['gitDecoration.addedResourceForeground']}">✓</span> 1204 modules transformed.<br>
      <span style="color:${c['editorWarning.foreground']}">⚠</span> Some chunks are larger than 500 kB after minification.<br>
      <span style="color:${c['gitDecoration.addedResourceForeground']}">✓</span> built in 3.42s</div></div>
  </div>
</div>
<div class="status"><span class="remote">⇄ Dev Container</span><span>⎇ main*</span><span style="color:${c['editorError.foreground']}">⊗ 0</span><span style="color:${c['editorWarning.foreground']}">⚠ 1</span><span style="margin-left:auto">Ln 13, Col 17</span><span>UTF-8</span><span>TypeScript JSX</span></div>
</div></body></html>`;
  writeFileSync(`${outDir}/preview-${mode}.html`, html);
  console.log('wrote', mode);
}
