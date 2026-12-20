const q=document.getElementById('q');
if(q){q.addEventListener('input',()=>{
  const t=q.value.toLowerCase();
  document.querySelectorAll('[data-entry]').forEach(el=>{
    el.style.display=el.dataset.entry.includes(t)?'':'none';
  });
});}
