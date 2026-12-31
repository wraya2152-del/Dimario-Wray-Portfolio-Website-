// Runs the code typed into the terminal on dimariowray.com.
// It lives in its own worker with its own security policy (see build.py): it can
// evaluate JavaScript, but it can't reach the page, the network or any other file,
// and the page shuts it down if it runs for too long.
'use strict';
var MAX = 200;
function fmt(v, depth) {
  depth = depth || 0;
  try {
    if (typeof v === 'string') return depth ? JSON.stringify(v) : v;
    if (typeof v === 'function') return '[Function' + (v.name ? ': ' + v.name : '') + ']';
    if (typeof v === 'undefined') return 'undefined';
    if (typeof v === 'bigint') return v + 'n';
    if (typeof v === 'symbol') return v.toString();
    if (v instanceof Error) return v.name + ': ' + v.message;
    if (Array.isArray(v)) return depth > 2 ? '[…]' : '[' + v.slice(0, 50).map(function (x) { return fmt(x, depth + 1); }).join(', ') + (v.length > 50 ? ', …' : '') + ']';
    if (v instanceof Map) return 'Map(' + v.size + ')';
    if (v instanceof Set) return 'Set(' + v.size + ')';
    if (v && typeof v === 'object') {
      if (depth > 2) return '{…}';
      var ks = Object.keys(v).slice(0, 30);
      return '{ ' + ks.map(function (k) { return k + ': ' + fmt(v[k], depth + 1); }).join(', ') + (Object.keys(v).length > 30 ? ', …' : '') + ' }';
    }
    return String(v);
  } catch (e) { return String(v); }
}
self.onmessage = function (e) {
  var out = [], id = e.data && e.data.id, code = String(e.data && e.data.code || '');
  function push(kind) { return function () { if (out.length < MAX) out.push([kind, Array.prototype.map.call(arguments, function (a) { return fmt(a); }).join(' ')]); }; }
  self.console = { log: push('log'), info: push('log'), debug: push('log'), table: push('log'), warn: push('warn'), error: push('err') };
  try {
    var r = (0, eval)(code);
    if (r && typeof r.then === 'function') {
      r.then(function (v) { out.push(['ret', fmt(v)]); done(); }, function (err) { out.push(['err', fmt(err)]); done(); });
      return;
    }
    if (r !== undefined || !out.length) out.push(['ret', fmt(r)]);
  } catch (err) { out.push(['err', fmt(err)]); }
  done();
  function done() { postMessage({ id: id, out: out.map(function (o) { return [o[0], String(o[1]).slice(0, 2000)]; }) }); }
};
