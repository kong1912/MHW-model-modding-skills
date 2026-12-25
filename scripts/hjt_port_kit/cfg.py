"""Settings for one build. CHAR=<name> picks chars/<name>.py; machine.json (made by setup.sh) says where the tools are.
Nothing about a character belongs in any other file of this kit."""
import importlib.util, json, os
K = os.path.dirname(os.path.abspath(__file__)); _m = json.load(open(os.path.join(K, 'machine.json'))); MACHINE = _m['machine']
CHAR = os.environ['CHAR']; _s = importlib.util.spec_from_file_location('settings', '%s/chars/%s.py' % (K, CHAR)); S = importlib.util.module_from_spec(_s); _s.loader.exec_module(S)
W = '%s/work/%s' % (MACHINE, CHAR); TEX = W + '/pictures'; SRC_TEX = W + '/source_tex/'; VAN = os.environ.get('VANILLA', MACHINE + '/vanilla'); ME = MACHINE + '/exporter/addons/MHW_Model_Editor'
ARMOR, SFX, TDIR, ZIP, T, SKINSRC, SHARE, INK, INKK = S.ARMOR, S.ARMOR[2:], S.TDIR, W + '/' + S.ZIP, S.T, S.SKINSRC, S.SHARE, S.INK, S.INKK
MAT = dict(S.MAT)
for _k, _v in INK.items(): MAT[_v] = ([], MAT[_k][1] + '_ink', None, 3.5, 0)
def png(k): return os.path.join(TEX, k + '.png')
