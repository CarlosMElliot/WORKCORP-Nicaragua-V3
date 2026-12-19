// WORKCORP interior motion: short, one-time viewport entrances. No simulated data.
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const plans = [
  {root:'.about-editorial', targets:[
    ['.about-intro-copy > .eyebrow, .about-intro-copy > h1, .about-intro-copy > .about-lead','rise'],
    ['.about-project-image img','photo'], ['.about-project figcaption > div','rise'],
    ['.about-numbers > div','rise'], ['.about-philosophy-top > div:first-child, .about-principles article, .about-values h2, .about-value-grid article','rise'],
    ['.about-method-heading, .about-method-grid article, .about-resources-inner > div, .about-faq .faq-heading, .about-faq .faq-group h3','rise'],
    ['.about-cover img','photo']
  ]},
  {root:'.service-showcase', targets:[
    ['.showcase-intro > div, .showcase-support > div, .credentials-section .section-heading','rise'],
    ['.showcase-service-photo img','photo'], ['.showcase-service-copy','rise']
  ]},
  {root:'.project-showcase', targets:[
    ['.showcase-intro > div, .showcase-sector-head, .showcase-case-content','rise'],
    ['.showcase-case-photo img','photo']
  ]},
  {root:'.contact-experience', targets:[
    ['.contact-info > .eyebrow, .contact-info > h1, .contact-info > .contact-lead, .contact-quick h2, .diagnostic-steps h2, #contact-form h2, #contact-form .form-intro, .contact-details-grid > div','rise'],
    ['.diagnostic-steps .step-mobile-icon','icon']
  ]}
];

const activeAnimations = new Map();
const observed = new Map();
let observer;

function stopMotion() {
  observer?.disconnect();
  for (const [element, animation] of activeAnimations) {
    animation.cancel();
    element.dataset.motionState = 'complete';
  }
  activeAnimations.clear();
}
function enter(element, kind, delay) {
  if (reducedMotion.matches || !element.getClientRects().length || typeof element.animate !== 'function') return;
  const mobile = matchMedia('(max-width:650px)').matches;
  const frames = kind === 'photo'
    ? [{opacity:.83, transform:'scale(1.025)'}, {opacity:1, transform:'none'}]
    : kind === 'icon'
      ? [{opacity:.75, transform:'translateY(8px) scale(.92)'}, {opacity:1, transform:'translateY(-3px) scale(1.02)',offset:.7}, {opacity:1,transform:'none'}]
      : [{opacity:.65, transform:'translateY('+ (mobile ? 10 : 16) +'px)'}, {opacity:1, transform:'none'}];
  element.dataset.motionState = 'entered';
  const animation = element.animate(frames, {
    duration: kind === 'photo' ? 720 : 540,
    delay, easing:'cubic-bezier(.2,.75,.25,1)', fill:'backwards'
  });
  activeAnimations.set(element, animation);
  animation.onfinish = () => {
    activeAnimations.delete(element);
    element.dataset.motionState = 'complete';
  };
}

if (!reducedMotion.matches && 'IntersectionObserver' in window && typeof Element.prototype.animate === 'function') {
  for (const plan of plans) {
    const root = document.querySelector(plan.root);
    if (!root) continue;
    for (const [selector, kind] of plan.targets) {
      // Existing credential and CTA reveal animations remain independent.
      for (const element of root.querySelectorAll(selector)) {
        if (!element.closest('.reveal')) observed.set(element, kind);
      }
    }
  }
  // Contact details are an adjacent section, not part of the contact form block.
  if (document.querySelector('.contact-experience')) {
    document.querySelectorAll('.contact-details-grid > div').forEach(element => observed.set(element,'rise'));
  }
  observer = new IntersectionObserver(entries => {
    let index = 0;
    const visible = entries.filter(entry => entry.isIntersecting);
    for (const entry of visible) {
      observer.unobserve(entry.target);
      enter(entry.target, observed.get(entry.target), Math.min(index++, 3) * 65);
    }
  }, {threshold:.08, rootMargin:'0px 0px -3% 0px'});
  for (const element of observed.keys()) observer.observe(element);
  // If a visitor tabs directly to an animated block, settle it immediately.
  document.addEventListener('focusin', event => {
    for (const [element, animation] of activeAnimations) {
      if (element === event.target || element.contains(event.target)) {
        animation.cancel();
        activeAnimations.delete(element);
        element.dataset.motionState = 'complete';
      }
    }
  });
  reducedMotion.addEventListener('change', () => { if (reducedMotion.matches) stopMotion(); });
}
