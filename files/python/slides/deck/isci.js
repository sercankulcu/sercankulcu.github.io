/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Python'u (Pyodide) sayfadan ayrı bir iş parçacığında çalıştırır; sonsuz döngü sayfayı dondurmaz. */
var ADRES = "https://cdn.jsdelivr.net/pyodide/v0.29.2/full/";
var hazir = null;
var HAZIRLIK = [
  "import builtins, sys, os, traceback, tempfile, importlib, base64, io, contextlib, json",
  "sys.dont_write_bytecode = True",
  "_yer = ''",
  "def _temizle():",
  "    global _yer",
  "    if _yer:",
  "        for ad, m in list(sys.modules.items()):",
  "            if (getattr(m, '__file__', None) or '').startswith(_yer): del sys.modules[ad]",
  "        if _yer in sys.path: sys.path.remove(_yer)",
  "    _yer = tempfile.mkdtemp(); os.chdir(_yer); sys.path.insert(0, _yer); importlib.invalidate_caches()",
  "def _calistir(kod, girdi, once='[]'):",
  "    _temizle()",
  "    satir = iter(girdi.split('\\n') if girdi else [])",
  "    def al(m=''):",
  "        print(m, end='')",
  "        try: s = next(satir)",
  "        except StopIteration: raise EOFError('EOF when reading a line') from None",
  "        print(s)",
  "        return s",
  "    builtins.input = al",
  "    sys.argv = ['program.py']",
  "    with open('program.py', 'w', encoding='utf8') as f: f.write(kod)",
  "    if 'matplotlib' in kod:",
  "        with open('matplotlibrc', 'w') as f: f.write('backend: Agg\\nfigure.figsize: 6.4, 3.8\\nfigure.dpi: 120\\nsavefig.dpi: 120\\nsavefig.bbox: tight\\n')",
  "        os.environ['MPLBACKEND'] = 'agg'",
  "        import warnings; warnings.filterwarnings('ignore', message='FigureCanvasAgg')",
  "    resim = []",
  "    try:",
  "        g = {'__name__': '__main__', '__file__': 'program.py'}",
  "        with contextlib.redirect_stdout(io.StringIO()):",
  "            for o in json.loads(once): exec(compile(o, 'once.py', 'exec'), g)",
  "        exec(compile(kod, 'program.py', 'exec'), g)",
  "    except SystemExit: pass",
  "    except BaseException as e:",
  "        sys.stdout.flush()",
  "        t = ''.join(traceback.format_exception(type(e), e, e.__traceback__.tb_next))",
  "        sys.stderr.write(t.replace('File \"' + _yer + '/', 'File \"'))",
  "    if 'matplotlib.pyplot' in sys.modules:",
  "        import matplotlib.pyplot as plt",
  "        for n in plt.get_fignums():",
  "            b = io.BytesIO(); plt.figure(n).savefig(b, format='png'); resim.append(base64.b64encode(b.getvalue()).decode())",
  "        plt.close('all')",
  "    sys.stdout.flush(); sys.stderr.flush()",
  "    return '|'.join(resim)"
].join("\n");

function yukle() {
  if (!hazir) {
    hazir = (async function () {
      importScripts(ADRES + "pyodide.js");
      var py = await loadPyodide({ indexURL: ADRES });
      var yaz = function () {
        var coz = new TextDecoder();
        return { write: function (b) { postMessage({ cikti: coz.decode(b, { stream: true }) }); return b.length; } };
      };
      py.setStdout(yaz());
      py.setStderr(yaz());
      py.runPython(HAZIRLIK);
      return py;
    })();
  }
  return hazir;
}

onmessage = async function (e) {
  try {
    var py = await yukle();
    await py.loadPackagesFromImports(e.data.kod, { messageCallback: function () {} });
    postMessage({ basladi: true });
    var resim = py.globals.get("_calistir")(e.data.kod, e.data.girdi, JSON.stringify(e.data.once || []));
    postMessage({ bitti: true, resim: resim });
  } catch (h) {
    hazir = null;
    postMessage({ hata: String(h && h.message || h) });
  }
};
