<!doctype html>

<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Calculator — JavaScript</title>
  <style>
    :root{
      --bg:#0f1724; --panel:#0b1220; --accent:#6ee7b7; --muted:#9aa9bf; --btn:#111827;
      --glass: rgba(255,255,255,0.03);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial;
    }
    *{box-sizing:border-box}
    html,body{height:100%}
    body{
      margin:0; display:grid; place-items:center; background:linear-gradient(180deg,#071026 0%, #071722 100%); color:#e6eef6;
      padding:24px;
    }
    .calculator{
      width:340px; max-width:96vw; background:linear-gradient(180deg,var(--panel), #071826); border-radius:14px; padding:18px; box-shadow: 0 10px 30px rgba(2,6,23,0.7);
    }
    .brand{display:flex;align-items:center;gap:10px;margin-bottom:12px}
    .logo{width:40px;height:40px;border-radius:10px;background:linear-gradient(135deg,var(--accent),#60a5fa);display:grid;place-items:center;font-weight:700;color:#022;}
    .title{font-weight:600}.display{
  background:var(--glass); padding:14px;border-radius:10px; margin-bottom:12px; min-height:64px; display:flex;flex-direction:column;justify-content:center;align-items:flex-end;
}
.previous{font-size:13px;color:var(--muted);opacity:0.9}
.current{font-size:28px;font-weight:600;word-break:break-all}

.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
button{
  border:0; padding:18px; border-radius:10px; font-size:18px; background:linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01)); color:inherit; cursor:pointer; box-shadow: 0 3px 10px rgba(2,6,23,0.6);
}
button:active{transform:translateY(1px)}
.span-2{grid-column:span 2}
.operator{background:linear-gradient(180deg,#0b1220, #051026); color:var(--accent); font-weight:600}
.eq{background:linear-gradient(180deg,#1e293b, #0f1724); color:white}

.muted{background:rgba(255,255,255,0.02); color:var(--muted)}

/* responsive touch-up */
@media (max-width:420px){
  .calculator{width:92vw}
  button{padding:14px;font-size:16px}
  .current{font-size:24px}
}

  </style>
</head>
<body>
  <main class="calculator" role="application" aria-label="Calculator">
    <div class="brand">
      <div class="logo">JS</div>
      <div>
        <div class="title">JavaScript Calculator</div>
        <div style="font-size:12px;color:var(--muted)">Basic, keyboard-friendly, accessible</div>
      </div>
    </div><section class="display" aria-live="polite">
  <div id="previous" class="previous" aria-hidden="true"></div>
  <div id="current" class="current" aria-label="Current value">0</div>
</section>

<div class="grid" role="group" aria-label="Calculator buttons">
  <button class="muted" data-action="clear" aria-label="All clear">AC</button>
  <button class="muted" data-action="back" aria-label="Backspace">⌫</button>
  <button class="muted" data-value="%" aria-label="Percent">%</button>
  <button class="operator" data-value="/" aria-label="Divide">÷</button>

  <button data-value="7">7</button>
  <button data-value="8">8</button>
  <button data-value="9">9</button>
  <button class="operator" data-value="*" aria-label="Multiply">×</button>

  <button data-value="4">4</button>
  <button data-value="5">5</button>
  <button data-value="6">6</button>
  <button class="operator" data-value="-" aria-label="Minus">−</button>

  <button data-value="1">1</button>
  <button data-value="2">2</button>
  <button data-value="3">3</button>
  <button class="operator" data-value="+" aria-label="Add">+</button>

  <button data-value="0" class="span-2">0</button>
  <button data-value="." aria-label="Decimal">.</button>
  <button class="eq" data-action="equals" aria-label="Equals">=</button>
</div>

  </main>  <script>
    // Simple, robust calculator logic
    (function(){
      const previousEl = document.getElementById('previous');
      const currentEl = document.getElementById('current');
      const buttons = document.querySelectorAll('button');

      let prev = '';
      let current = '0';
      let overwrite = true; // when next digit should replace current

      function updateDisplay(){
        previousEl.textContent = prev;
        currentEl.textContent = current;
      }

      function inputDigit(d){
        if(overwrite){
          current = (d === '.') ? '0.' : String(d);
          overwrite = false;
        } else {
          if(d === '.' && current.includes('.')) return; // prevent multiple decimals
          current = current === '0' && d !== '.' ? String(d) : current + d;
        }
      }

      function chooseOperator(op){
        if(prev === '' && !isNaN(Number(current))){
          prev = current + ' ' + op;
          overwrite = true;
        } else if(prev !== ''){
          // compute previous
          const computed = compute(prev, current);
          prev = computed + ' ' + op;
          current = String(computed);
          overwrite = true;
        }
      }

      function compute(prevStr, currStr){
        // prevStr example: "12 +"
        const [left, operator] = prevStr.split(' ');
        const a = Number(left);
        const b = Number(currStr);
        if(isNaN(a) || isNaN(b)) return '0';
        switch(operator){
          case '+': return (a + b);
          case '-': return (a - b);
          case '*': return (a * b);
          case '/': return b === 0 ? 'Error' : (a / b);
          default: return b;
        }
      }

      function applyPercent(){
        const num = Number(current);
        if(isNaN(num)) return;
        current = String(num / 100);
        overwrite = true;
      }

      function handleEquals(){
        if(prev === '') return;
        const result = compute(prev, current);
        current = String(result);
        prev = '';
        overwrite = true;
      }

      function clearAll(){ prev = ''; current = '0'; overwrite = true; }
      function backspace(){
        if(overwrite || current.length === 1){ current = '0'; overwrite = true; }
        else { current = current.slice(0,-1); }
      }

      buttons.forEach(btn => {
        btn.addEventListener('click', ()=>{
          const val = btn.dataset.value;
          const action = btn.dataset.action;
          if(val){
            if(['+','-','*','/'].includes(val)){
              chooseOperator(val);
            } else if(val === '%'){
              applyPercent();
            } else if(val === '.'){
              inputDigit('.');
            } else {
              inputDigit(val);
            }
            updateDisplay();
          } else if(action){
            if(action === 'clear') clearAll();
            else if(action === 'back') backspace();
            else if(action === 'equals') handleEquals();
            updateDisplay();
          }
        });
      });

      // keyboard support
      window.addEventListener('keydown', (e)=>{
        const key = e.key;
        if((/\d/).test(key)){
          inputDigit(key); updateDisplay();
        } else if(key === '.'){
          inputDigit('.'); updateDisplay();
        } else if(key === 'Backspace'){
          backspace(); updateDisplay();
        } else if(key === 'Escape'){
          clearAll(); updateDisplay();
        } else if(key === 'Enter' || key === '='){
          handleEquals(); updateDisplay();
        } else if(key === '%'){
          applyPercent(); updateDisplay();
        } else if(['+','-','*','/'].includes(key)){
          chooseOperator(key); updateDisplay();
        }
      });

      // init
      updateDisplay();
    })();
  </script></body>
</html>
