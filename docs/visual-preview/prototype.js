"use strict";
const initialTasks = [
  {id:101,column:"backlog",title:"Draft release notes",description:"Summarize the new onboarding and board updates.",priority:"Medium",assignee:"Farhad Valizadegan",due:"2027-01-08",completed:false},
  {id:102,column:"backlog",title:"Review mobile empty states",description:"Check the narrow-screen workspace experience.",priority:"Low",assignee:"Jamie Lee",due:"2027-01-11",completed:false},
  {id:103,column:"progress",title:"Implement task validation",description:"Exercise rejected input and recoverable errors.",priority:"High",assignee:"Sam Rivera",due:"2027-01-04",completed:false},
  {id:104,column:"progress",title:"Connect board settings",description:"Keep board permissions explicit.",priority:"Medium",assignee:"Farhad Valizadegan",due:"2027-01-06",completed:false},
  {id:105,column:"review",title:"Verify private board access",description:"Check nested routes and visible activity.",priority:"Urgent",assignee:"Jamie Lee",due:"2027-01-05",completed:false},
  {id:106,column:"review",title:"Update workflow documentation",description:"Link movement and WIP acceptance checks.",priority:"Low",assignee:"Sam Rivera",due:"2027-01-07",completed:true},
  {id:107,column:"done",title:"Validate session recovery",description:"Keep sign-in and retry paths distinct.",priority:"High",assignee:"Farhad Valizadegan",due:"2026-12-29",completed:true},
];
const columns = [
  {id:"backlog",label:"Backlog",limit:null},
  {id:"progress",label:"In progress",limit:2},
  {id:"review",label:"Review",limit:2},
  {id:"done",label:"Done",limit:null},
];
const state = {tasks:structuredClone(initialTasks),view:"overview"};
const $ = id => document.getElementById(id);
const content = $("content"), crumbs = $("crumbs"), dialog = $("task-dialog");
const projects=[{name:"Product launch",status:"Active",descr:"Plan and deliver the next onboarding release."},{name:"Quality improvements",status:"Planning",descr:"Prioritize accessibility, polish and regression checks."}];
let activeTaskId = null, sourceColumn = null, lastOpener = null, noticeTimer = null;
const esc = value => String(value??"").replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;").replaceAll("'","&#39;");
const title = name=>esc(name);
const initials = name => esc(name.split(" ").map(p=>p[0]).join("").slice(0,2));
const activeCount = (column, ignore=null)=>state.tasks.filter(t=>t.column===column&&!t.completed&&t.id!==ignore).length;
const columnFor = id=>columns.find(c=>c.id===id);
const taskById = id=>state.tasks.find(t=>t.id===Number(id));
function capacityAllowed(column, completed, ignore=null){
  const limit=columnFor(column)?.limit;
  return completed||limit===null||activeCount(column,ignore)<limit;
}
function notify(text){clearTimeout(noticeTimer);$("notice").textContent=text;noticeTimer=setTimeout(()=>{$("notice").textContent="";},5500);}
function heading(name,sub,extra="",actions=""){return `<header class="hero"><div><h1>${title(name)}</h1>${sub?'<p>'+esc(sub)+'</p>':''}${extra}</div>${actions?'<div class="hero-actions">'+actions+'</div>':''}</header>`;}
function nav(route){location.hash=route}
function setTheme(pref){
  $("theme").value=pref;
  document.documentElement.dataset.theme=pref==="system"?(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"):pref;
  if(currentRoute()==="design")render();
}
function currentRoute(){const hash=location.hash.slice(1);return ["dashboard","workspace","project","board","design"].includes(hash)?hash:"board";}
function setCrumbs(route){
  const trail=[["dashboard","Workspaces"],["workspace","Workspace"],["project","Project"],["board","Board"]];
  crumbs.innerHTML=route==="design"?'<span aria-current="page">Design system</span>':trail.slice(0,trail.findIndex(x=>x[0]===route)+1).map(([id,label],i)=>`${i?'<span aria-hidden="true">/</span>':''}${id===route?`<span aria-current="page">${label}</span>`:`<a href="#${id}">${label}</a>`}`).join("");
  document.querySelectorAll(".app-bar nav a").forEach(a=>{const selected=route==="design"?a.hash==="#design":a.hash==="#dashboard";if(selected)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");});
}
function card(name,desc,label,route,info){
  return `<article class="card"><div class="header"><div><span class="avatar" aria-hidden="true">${initials(name)}</span><h3>${esc(name)}</h3></div><span class="role">${esc(label)}</span></div><p>${esc(desc)}</p><div class="card-footer"><span class="meta">${esc(info)}</span><a href="#${route}">Open ${route} →</a></div></article>`;
}
function dashboard(){
  return heading("Dashboard","","<div class='account'><span class='avatar'>FV</span><p>Welcome back, Farhad Valizadegan.</p></div>","<a class='secondary' href='#workspace'>Open workspace</a>")+
   `<section><div class="toolbar"><div><h2>Your workspaces</h2><p>View the workspaces you belong to.</p></div><span class="meta">1 fictional workspace</span></div><label class="meta" for="workspace-search">Find a workspace</label><br><input class="search" id="workspace-search" type="search" placeholder="Search workspaces" data-filter="workspace-cards"><div class="grid" id="workspace-cards">${card("Studio team","An illustrative workspace for planning collaborative product work.","Owner","workspace","2 projects · 3 members")}</div><p class="empty" id="workspace-cards-empty" hidden>No workspace matches your search. Clear the query.</p></section>`;
}
function workspace(){
  const complete=state.tasks.filter(t=>t.completed).length;
  return heading("Studio team","Collaborative product planning and delivery.",'<p class="meta">studio-team · Workspace owner</p>','<span class="role">Private workspace</span><a href="#dashboard" class="secondary">Back to dashboard</a>')+
  `<section><div class="section-title"><h2>Workspace analytics</h2><span class="meta">Computed from visible fixture tasks</span></div><div class="stats">${[["Projects",2,"Illustrative projects"],["Boards",1,"Visible board"],["Completed",complete,"Done on this board"],["Active",state.tasks.length-complete,"Tasks not completed"]].map(x=>`<article class="summary"><p class="meta">${x[0]}</p><p class="num">${x[1]}</p><p class="meta">${x[2]}</p></article>`).join("")}</div></section>
  <section><div class="section-title"><h2>Workspace projects</h2><span class="meta">2 projects</span></div><div class="grid">${card(projects[0].name,projects[0].descr,projects[0].status,"project","1 board · Due Jan 15")}${`<article class="card"><div class="header"><div><span class="avatar">QI</span><h3>${projects[1].name}</h3></div><span class="role">${projects[1].status}</span></div><p>${projects[1].descr}</p><div class="card-footer"><span class="meta">No boards in this specimen</span></div></article>`}</div></section>
  <section class="two-up"><article class="panel"><div class="section-title"><h2>Upcoming tasks</h2><a href="#board">Open board</a></div>${state.tasks.filter(t=>!t.completed).slice().sort((a,b)=>a.due.localeCompare(b.due)).slice(0,3).map(t=>`<div class="list-row"><div><strong>${esc(t.title)}</strong><p>Product launch / ${esc(columnFor(t.column).label)} · ${esc(t.due)}</p></div><span class="tag ${t.priority.toLowerCase()}">${t.priority}</span></div>`).join("")}</article>
  <article class="panel"><div class="section-title"><h2>Workspace members</h2><span class="meta">3</span></div>${[["Farhad Valizadegan","Owner"],["Jamie Lee","Manager"],["Sam Rivera","Member"]].map(x=>`<div class="list-row"><div class="member-name"><span class="avatar">${initials(x[0])}</span><strong>${x[0]}</strong></div><span class="role">${x[1]}</span></div>`).join("")}</article></section>
  <section><article class="panel"><h2>Recent activity</h2><div class="list-row"><div><strong><span class="activity-dot"></span>Jamie moved a task to Review</strong><p>Illustrative activity item · Product launch</p></div></div><div class="list-row"><div><strong><span class="activity-dot"></span>Farhad completed a session recovery check</strong><p>Illustrative activity item · Product launch</p></div></div></article></section>`;
}
function project(){
  return heading("Product launch","Plan and deliver the next onboarding release.",'<p class="meta">product-launch · Start Dec 28, 2026 · Due Jan 15, 2027</p>','<span class="role">Active</span><a href="#workspace" class="secondary">Back to workspace</a>')+
    `<section><div class="toolbar"><div><h2>Project boards</h2><p>Organize ordered work and see its current state.</p></div><a href="#board" class="primary">Open delivery board</a></div><div class="grid" style="margin-top:1rem">${card("Delivery board","Move tasks from the backlog through review to completion.","Workspace","board","4 columns · "+state.tasks.length+" tasks")}</div></section>`;
}
function renderTask(t){
  return `<article class="task-card" data-task="${t.id}" data-completed="${t.completed}" draggable="true">
   <div class="task-top"><span class="meta">KF-${t.id}</span><span class="tag ${t.completed?"done":t.priority.toLowerCase()}">${t.completed?"Completed":t.priority+" priority"}</span></div>
   <button class="task-title" data-edit="${t.id}" title="Edit ${esc(t.title)}">${esc(t.title)}</button><p class="task-desc">${esc(t.description)}</p>
   <div class="task-meta"><span class="tiny-avatar" title="${esc(t.assignee)}">${initials(t.assignee)}</span><span class="assignee-name">${esc(t.assignee)}</span><span>Due ${esc(t.due||"Not set")}</span></div>
   <div class="task-actions"><button class="secondary" type="button" data-toggle="${t.id}">${t.completed?"Reopen":"Complete"}</button><select data-move="${t.id}" aria-label="Move ${esc(t.title)} to column"><option value="" selected>Move to…</option>${columns.filter(c=>c.id!==t.column).map(c=>`<option value="${c.id}">${c.label}</option>`).join("")}</select></div>
  </article>`;
}
function board(){
  return heading("Delivery board","Organize launch tasks across four workflow stages.",'<p class="meta">delivery-board · Created by Farhad Valizadegan · Dec 28, 2026</p>','<span class="role">Workspace</span><a href="#project" class="secondary">Back to project</a>')+
  `<section><div class="toolbar"><div><h2>Board workflow</h2><p>Drag tasks or choose a destination. Active tasks count toward WIP.</p></div><div class="toolbar-actions"><div class="view-switch" role="group" aria-label="Board view"><button data-view="detailed" type="button" aria-pressed="${state.view==="detailed"}">Detailed</button><button data-view="overview" type="button" aria-pressed="${state.view==="overview"}">Overview</button></div></div></div><div id="board-alert" class="alert" role="alert" hidden></div>
  <div class="board ${state.view}" aria-label="Board columns">${columns.map((c,i)=>{const count=activeCount(c.id);const list=state.tasks.filter(t=>t.column===c.id);return `<article class="lane" data-column="${c.id}" data-tone="${i}"><header class="lane-head"><div><h3>${c.label}</h3><span class="meta">Position ${i} · ${list.length} tasks</span></div><span class="lane-capacity ${c.limit!==null&&count>=c.limit?"full":""}">${c.limit===null?"No limit":count+"/"+c.limit+" WIP"}</span></header><div class="lane-tasks">${list.length?list.map(renderTask).join(""):'<p class="lane-empty">Drop a task here or add a new one.</p>'}</div><button class="secondary add-task" data-add="${c.id}">+ Add task</button></article>`}).join("")}</div>
  <p class="meta">Prototype behavior: moves and edits update only this page session; production uses authenticated API operations and server-authoritative validation.</p></section>`;
}
function design(){
  const names=["canvas","surface","heading","body-text","muted","accent","link","mint","violet","warning","danger","paper-top","paper-bottom","tray","material-top","material-bottom","line","blue-tint","mint-tint","warning-tint"];
  const computed=getComputedStyle(document.documentElement);
  return heading("Design system","KanbanFlow's skeuomorphic workbench: machined chrome, enamel actions, recessed lanes, and paper-like tasks.",'<p class="meta">Color values come from the application theme tokens.</p>','<a class="secondary" href="#board">Open board</a>')+
  `<section><div class="section-title"><h2>Semantic palette</h2><span class="meta">Current appearance: ${document.documentElement.dataset.theme}</span></div><div class="swatch-grid">${names.map(n=>`<article class="swatch"><div class="paint" style="background:var(--${n})"></div><div class="caption"><strong>${n}</strong><br><code>${esc(computed.getPropertyValue("--"+n).trim())}</code></div></article>`).join("")}</div></section>
  <section class="specimens"><article class="panel"><h2>Typography</h2><h1>Page heading</h1><h2>Section heading</h2><h3>Resource heading</h3><p>Readable body text supports task decisions and feedback.</p><p class="meta">Supporting metadata · 0.82rem specimen</p></article>
  <article class="panel"><h2>Controls and states</h2><div class="inline-actions"><button class="primary" data-specimen>Primary</button><button class="secondary" data-specimen>Secondary</button><button class="primary" disabled>Disabled</button></div><label class="meta" for="specimen-text">Example input</label><input id="specimen-text" placeholder="Type here to check focus"><div><span class="tag low">Low</span><span class="tag medium">Medium</span><span class="tag high">High</span><span class="tag urgent">Urgent</span><span class="tag done">Completed</span></div><p class="alert">Example error: WIP limit reached. Choose another column or complete an active task.</p></article></section>`;
}
function render(){
  const route=currentRoute();setCrumbs(route);content.innerHTML=({dashboard,workspace,project,board,design})[route]();document.title="KanbanFlow · "+route[0].toUpperCase()+route.slice(1)+" prototype";
}
function focusTask(id){content.querySelector(`[data-edit="${id}"]`)?.focus();}
function move(id,destination){
  const t=taskById(id);if(!t||!columnFor(destination)||t.column===destination)return;
  if(!capacityAllowed(destination,t.completed,t.id)){
    render();const alert=$("board-alert");if(alert){alert.hidden=false;alert.textContent=columnFor(destination).label+" has reached its active-task WIP limit. Move rejected; the task stayed in its original column.";}focusTask(t.id);notify("Move rejected.");return;
  }
  t.column=destination;render();focusTask(t.id);notify("Moved "+t.title+" to "+columnFor(destination).label+".");
}
function toggle(id){
  const t=taskById(id);if(!t)return;
  if(t.completed&&!capacityAllowed(t.column,false,t.id)){
    const alert=$("board-alert");alert.hidden=false;alert.textContent="The column is at its active-task WIP limit. The task remains completed.";notify("Reopen rejected.");return;
  }
  t.completed=!t.completed;render();focusTask(t.id);notify(t.completed?"Task completed.":"Task reopened.");
}
function openTask(id,column){
  const t=taskById(id);activeTaskId=t?.id??null;sourceColumn=t?.column??column;lastOpener=document.activeElement;
  $("task-key").textContent=t?"KF-"+t.id:"New task";$("task-dialog-title").textContent=t?"Edit task":"Add task";
  $("task-title").value=t?.title??"";$("task-description").value=t?.description??"";$("task-priority").value=t?.priority??"Medium";$("task-assignee").value=t?.assignee??"Unassigned";$("task-due").value=t?.due??"";$("task-completed").checked=t?.completed??false;
  $("task-column").innerHTML=columns.map(c=>`<option value="${c.id}">${c.label}</option>`).join("");$("task-column").value=sourceColumn;
  $("form-error").hidden=true;dialog.showModal();$("task-title").focus();
}
function closeTask(){dialog.close();if(lastOpener?.isConnected)lastOpener.focus();}
$("task-form").addEventListener("submit",event=>{
  event.preventDefault();const title=$("task-title").value.trim();const completed=$("task-completed").checked;const column=$("task-column").value;
  if(!title||!capacityAllowed(column,completed,activeTaskId)){
    $("form-error").textContent=!title?"Task title is required.":"This column is at its active-task WIP limit. Choose another column or complete the task.";$("form-error").hidden=false;return;
  }
  const task={id:activeTaskId??Math.max(100,...state.tasks.map(t=>t.id))+1,column,title,description:$("task-description").value.trim(),priority:$("task-priority").value,assignee:$("task-assignee").value,due:$("task-due").value,completed};
  if(activeTaskId===null)state.tasks.push(task);else state.tasks=state.tasks.map(t=>t.id===activeTaskId?task:t);
  dialog.close();render();focusTask(task.id);notify("Saved task in the prototype.");
});
["close-task","cancel-task"].forEach(id=>$(id).addEventListener("click",closeTask));
dialog.addEventListener("cancel",event=>{event.preventDefault();closeTask();});
content.addEventListener("click",event=>{
  const button=event.target.closest("button");if(!button)return;
  const {edit,toggle:complete,add,view,specimen}=button.dataset;
  if(edit)openTask(edit,null);else if(complete)toggle(complete);else if(add)openTask(null,add);else if(view){state.view=view;render();content.querySelector(`[data-view="${view}"]`)?.focus();}else if(specimen!==undefined)notify("Example control activated.");
});
content.addEventListener("change",event=>{if(event.target.dataset.move&&event.target.value)move(event.target.dataset.move,event.target.value);});
content.addEventListener("input",event=>{
  const target=event.target;if(!target.dataset.filter)return;const grid=$(target.dataset.filter);let visible=0;const query=target.value.trim().toLowerCase();
  [...grid.children].forEach(card=>{card.hidden=!card.textContent.toLowerCase().includes(query);if(!card.hidden)visible++;});$(target.dataset.filter+"-empty").hidden=visible!==0;
});
content.addEventListener("dragstart",e=>{const card=e.target.closest("[data-task]");if(card){e.dataTransfer.effectAllowed="move";e.dataTransfer.setData("text/plain",card.dataset.task);}});
content.addEventListener("dragover",e=>{const lane=e.target.closest("[data-column]");if(lane){e.preventDefault();e.dataTransfer.dropEffect="move";lane.classList.add("drag-over");}});
content.addEventListener("dragleave",e=>{const lane=e.target.closest("[data-column]");if(lane&&!lane.contains(e.relatedTarget))lane.classList.remove("drag-over");});
content.addEventListener("drop",e=>{const lane=e.target.closest("[data-column]");if(lane){e.preventDefault();lane.classList.remove("drag-over");move(e.dataTransfer.getData("text/plain"),lane.dataset.column);}});
content.addEventListener("dragend",()=>content.querySelectorAll(".drag-over").forEach(lane=>lane.classList.remove("drag-over")));
$("theme").addEventListener("change",e=>setTheme(e.target.value));
matchMedia("(prefers-color-scheme: dark)").addEventListener("change",()=>{if($("theme").value==="system")setTheme("system");});
$("reset").addEventListener("click",()=>{state.tasks=structuredClone(initialTasks);state.view="overview";render();notify("Demo reset to its original fictional data.");});
addEventListener("hashchange",()=>{render();content.focus({preventScroll:true});window.scrollTo({top:0,behavior:"instant"});});
render();
