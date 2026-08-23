document.querySelectorAll('.compare').forEach(function(wrap){
  var afterPane = wrap.querySelector('.pane.after');
  var handle = wrap.querySelector('.slider-handle');
  var range = wrap.querySelector('.compare-range');
  function update(val){
    afterPane.style.clipPath = 'inset(0 0 0 ' + val + '%)';
    handle.style.left = val + '%';
  }
  range.addEventListener('input', function(e){ update(e.target.value); });
  update(50);
});
