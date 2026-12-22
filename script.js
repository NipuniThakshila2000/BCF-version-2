const menuButton=document.querySelector('.menu-toggle');
const menu=document.querySelector('.nav');
if(menuButton&&menu){const setMenu=open=>{menu.classList.toggle('open',open);menuButton.setAttribute('aria-expanded',String(open));menuButton.setAttribute('aria-label',open?'Close menu':'Open menu')};menuButton.addEventListener('click',()=>setMenu(!menu.classList.contains('open')));menu.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>setMenu(false)));document.addEventListener('keydown',event=>{if(event.key==='Escape')setMenu(false)});document.addEventListener('click',event=>{if(menu.classList.contains('open')&&!menu.contains(event.target)&&!menuButton.contains(event.target))setMenu(false)});window.matchMedia('(min-width: 821px)').addEventListener('change',event=>{if(event.matches)setMenu(false)})}
const form=document.querySelector('#contact-form');
if(form){let prepared='';form.addEventListener('submit',event=>{event.preventDefault();if(!form.reportValidity())return;const data=new FormData(form);const name=String(data.get('name')||'').trim();const email=String(data.get('email')||'').trim();const organisation=String(data.get('organisation')||'').trim();const topic=String(data.get('topic')||'General enquiry');const message=String(data.get('message')||'').trim();prepared=`Name: ${name}\nEmail: ${email}\nOrganisation: ${organisation || 'Not provided'}\nTopic: ${topic}\n\n${message}`;const subject=`BCF LANKA enquiry: ${topic}`;const result=document.querySelector('.form-result');const preview=document.querySelector('#prepared-enquiry');preview.textContent=prepared;result.hidden=false;window.location.href=`mailto:info@bcflanka.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(prepared)}`});document.querySelector('#copy-enquiry')?.addEventListener('click',async event=>{try{await navigator.clipboard.writeText(prepared);event.currentTarget.textContent='Copied enquiry'}catch{event.currentTarget.textContent='Select the text below to copy'}})}

// Scroll motion is progressive enhancement: content remains visible without JS.
const header=document.querySelector('.header');
if(header){
  let queued=false;
  const updateHeader=()=>{
    header.classList.toggle('is-scrolled',window.scrollY>12);
    const scrollable=Math.max(1,document.documentElement.scrollHeight-window.innerHeight);
    header.style.setProperty('--page-progress',String(Math.max(0,Math.min(1,window.scrollY/scrollable))));
    queued=false;
  };
  const queueHeader=()=>{if(!queued){queued=true;requestAnimationFrame(updateHeader)}};
  updateHeader();
  window.addEventListener('scroll',queueHeader,{passive:true});
  window.addEventListener('resize',queueHeader,{passive:true});
  window.addEventListener('load',queueHeader,{once:true});
}
const motionQuery=window.matchMedia('(prefers-reduced-motion: reduce)');
if('IntersectionObserver' in window&&!motionQuery.matches){
  const revealGroups=[
    '.hero-rail-inner > *','.intro-grid > *','.value-grid > *','.feature-grid > *',

    '.section-heading > *','.product-grid > *','.project-feature-content > *',
    '.split-section > *','.number-grid > *','.process-grid > *',
    '.partner-grid > *','.product-detail-grid > *','.contact-grid > *',
    '.cta-inner > *','.footer-top > *',
    '.reference-section > .container > .eyebrow','.reference-section > .container > h2',
    '.reference-section > .container > p','.reference-grid > article',
    '.reference-faq > details','.about-leadership-intro > *','.about-leaders > article',
    '.tech-system-heading > *','.tech-system-figure','.tech-system-cards > article',
    '.project-proposal-layout > *','.project-foundations-heading > *',
    '.project-foundations-grid > article','.contact-hero .container > *',
    '.simple-hero .container > *','.legal-copy > *'
  ];
  const elements=[...document.querySelectorAll(revealGroups.join(','))];
  const observer=new IntersectionObserver((entries)=>{
    for(const entry of entries){
      if(entry.isIntersecting){
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    }
  },{threshold:0.08,rootMargin:'0px 0px -30px 0px'});
  for(const element of elements){
    element.classList.add('reveal');
    if(element.matches('article,.product-card,.hero-rail a'))element.classList.add('reveal-card');
    if(element.matches('.feature-image,.product-detail-visual,.tech-system-figure,.project-proposal-facts'))element.classList.add('reveal-image');
    if(element.matches('h1,h2,h3'))element.classList.add('reveal-title');
    const siblings=[...element.parentElement.children].filter(child=>elements.includes(child));
    element.style.setProperty('--reveal-delay',`${Math.min(siblings.indexOf(element),3)*85}ms`);
    observer.observe(element);
  }
  document.documentElement.classList.add('js-motion');
  motionQuery.addEventListener('change',event=>{
    if(event.matches)document.documentElement.classList.remove('js-motion');
  });
}
