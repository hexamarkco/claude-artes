# Motor WebKitGTK (Linux). Foi o usado nas artes de abril de 2027. Pede python3-gi, gir1.2-webkit2-4.1 e xvfb.
import sys, gi
gi.require_version('WebKit2', '4.1'); gi.require_version('Gtk', '3.0')
from gi.repository import WebKit2, Gtk, GLib
src, out, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
w = Gtk.OffscreenWindow(); w.set_default_size(W, H)
v = WebKit2.WebView(); s = v.get_settings()
s.set_allow_file_access_from_file_urls(True); s.set_hardware_acceleration_policy(WebKit2.HardwareAccelerationPolicy.NEVER)
v.set_size_request(W, H); w.add(v); w.show_all()
def pronto(o, r): o.get_snapshot_finish(r).write_to_png(out); Gtk.main_quit()
def foto(): v.get_snapshot(WebKit2.SnapshotRegion.FULL_DOCUMENT, WebKit2.SnapshotOptions.NONE, None, pronto); return False
v.connect('load-changed', lambda o, e: GLib.timeout_add(1500, foto) if e == WebKit2.LoadEvent.FINISHED else None)
GLib.timeout_add(60000, Gtk.main_quit)
v.load_uri('file://' + src); Gtk.main()
