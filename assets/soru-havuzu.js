(()=>{
  'use strict';
  const jsonUrl=new URL('sorular.json', document.currentScript.src);
  const cacheKey='quizMountainSeenQuestionsV1';
  const GAMES=['flappy','grammar','grammar_astronaut','knight_rush'];
  const EXPECTED={flappy:500,grammar:500,grammar_astronaut:500,knight_rush:500};
  let memory={};for(const k of GAMES)memory[k]=[];
  try {const obj=JSON.parse(localStorage.getItem(cacheKey)||'{}'); for(const k of GAMES)if(Array.isArray(obj[k]))memory[k]=obj[k].filter(x=>typeof x==='string');}catch(_){}
  const persist=()=>{try{localStorage.setItem(cacheKey,JSON.stringify(memory))}catch(_){}};
  const ready=fetch(jsonUrl).then(r=>{if(!r.ok)throw Error('Question bank HTTP '+r.status);return r.json()}).then(data=>{
    for(const k of GAMES)if(!Array.isArray(data.games?.[k])||data.games[k].length!==EXPECTED[k])throw Error('Invalid question bank: '+k);
    return data.games;
  });
  window.quizQuestions={ready, pick(game, pool){
    if(!Array.isArray(pool)||!pool.length)throw Error('Empty question pool');
    try {const stored=JSON.parse(localStorage.getItem(cacheKey)||'{}');for(const k of GAMES)if(Array.isArray(stored[k]))memory[k]=stored[k].filter(x=>typeof x==='string');}catch(_){}
    const valid=new Set(pool.map(q=>q.id)); let seen=new Set((memory[game]||[]).filter(id=>valid.has(id)));
    let available=pool.filter(q=>!seen.has(q.id));
    if(!available.length){const last=memory[game][memory[game].length-1];seen.clear();memory[game]=[];available=pool.length>1?pool.filter(q=>q.id!==last):pool.slice()}
    const q=available[Math.floor(Math.random()*available.length)];
    memory[game].push(q.id); persist();return q;
  }};
})();
