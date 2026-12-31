#!/usr/bin/python3
"""A window with the common controls: gallery.py 3|4|adw"""
import sys, gi
kind = sys.argv[1]
gi.require_version("Gtk", "3.0" if kind == "3" else "4.0")
if kind == "adw":
    gi.require_version("Adw", "1")
    from gi.repository import Adw
from gi.repository import Gtk, GLib, Gio

def sizes(w, depth=0):
    """Print the title bar height, and what makes it taller than 32 px."""
    if kind == "3":
        kids = w.get_children() if isinstance(w, Gtk.Container) else []; f = []
        if isinstance(w, Gtk.HeaderBar): w.forall(lambda c: f.append(c)); kids = f
        name, high = w.get_path().iter_get_object_name(-1) or type(w).__name__, w.get_preferred_height()[0]
    else:
        kids, c = [], w.get_first_child()
        while c: kids.append(c); c = c.get_next_sibling()
        name, high = w.get_css_name(), w.measure(Gtk.Orientation.VERTICAL, -1)[0]
    if depth == 0 or high > 32: print("size", "." * depth, name, high, file=sys.stderr)
    for k in kids: sizes(k, depth + 1)


def add(box, w, **k):
    box.pack_start(w, k.get("expand", False), k.get("expand", False), 0) if kind == "3" else box.append(w)
    return w

def box(v=False, gap=8):
    return Gtk.Box(orientation=Gtk.Orientation.VERTICAL if v else Gtk.Orientation.HORIZONTAL, spacing=gap)

def button(text, *css):
    b = Gtk.Button(label=text)
    for c in css: b.get_style_context().add_class(c)
    return b

def content():
    page = box(True, 12)
    for f in ("top", "bottom", "start", "end"): getattr(page, f"set_margin_{f}")(16)
    r = add(page, box())
    for b in (button("Save", "suggested-action"), button("Cancel"), button("Delete", "destructive-action"), button("Flat", "flat")): add(r, b)
    off = add(r, button("Disabled")); off.set_sensitive(False)
    e = add(page, Gtk.Entry()); e.set_text("Text field")
    r = add(page, box()); add(r, Gtk.SpinButton.new_with_range(0, 100, 1)); c = Gtk.ComboBoxText(); [c.append_text(x) for x in ("First choice", "Second")]; c.set_active(0); add(r, c)
    r = add(page, box(gap=14))
    for on in (True, False): x = add(r, Gtk.CheckButton(label="Check")); x.set_active(on)
    if kind == "3":
        a = Gtk.RadioButton.new_with_label(None, "One"); b = Gtk.RadioButton.new_with_label_from_widget(a, "Two")
    else:
        a, b = Gtk.CheckButton(label="One"), Gtk.CheckButton(label="Two"); b.set_group(a); a.set_active(True)
    add(r, a); add(r, b)
    for on in (True, False): s = add(r, Gtk.Switch()); s.set_active(on); s.set_valign(Gtk.Align.CENTER)
    s = add(page, Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, 100, 1)); s.set_value(40); s.set_draw_value(False)
    p = add(page, Gtk.ProgressBar()); p.set_fraction(.6)
    r = add(page, box()); F = Gtk.StateFlags
    for t, f in (("Hover", F.PRELIGHT), ("Pressed", F.ACTIVE), ("Focus", F.FOCUSED | getattr(F, "FOCUS_VISIBLE", F.FOCUSED)), ("Checked", F.CHECKED)):
        b = add(r, button(t)); GLib.timeout_add(900, lambda b=b, f=f: b.set_state_flags(f, False))
    n = Gtk.Notebook()
    for t in ("Open tab", "Second", "Third"):
        l = Gtk.ListBox()
        if kind != "3": l.add_css_class("navigation-sidebar")
        else: l.get_style_context().add_class("sidebar")
        for i in ("Documents", "Downloads", "Music"):
            w = Gtk.Label(label=i, xalign=0); (l.add if kind == "3" else l.append)(w)
        l.select_row(l.get_row_at_index(1)); n.append_page(l, Gtk.Label(label=t))
    add(page, n, expand=True)
    return page

def start(app):
    if kind == "adw":
        w = Adw.ApplicationWindow(application=app); v = Adw.ToolbarView(); bar = Adw.HeaderBar(); v.add_top_bar(bar); b = box(True, 0); b.append(content())
        g = Adw.PreferencesGroup(title="Settings group"); 
        for x in (Adw.SwitchRow(title="Switch row", active=True), Adw.EntryRow(title="Entry row"), Adw.ActionRow(title="Action row", subtitle="With a second line")): g.add(x)
        for f in ("bottom", "start", "end"): getattr(g, f"set_margin_{f}")(16)
        b.append(g); v.set_content(b); w.set_content(v)
    else:
        w = Gtk.ApplicationWindow(application=app); h = Gtk.HeaderBar(); w.set_titlebar(h)
        if kind == "3": h.set_show_close_button(True); h.set_title("GTK 3")
        (w.add if kind == "3" else w.set_child)(content())
    menu = Gio.Menu()
    for x in ("New window", "Preferences", "About"): menu.append(x, None)
    mb = Gtk.MenuButton(); mb.set_menu_model(menu)
    if kind == "3": mb.set_image(Gtk.Image.new_from_icon_name("open-menu-symbolic", Gtk.IconSize.MENU)); h.pack_end(mb)
    elif kind == "4": mb.set_icon_name("open-menu-symbolic"); h.pack_end(mb)
    else: mb.set_icon_name("open-menu-symbolic"); bar.pack_end(mb)
    GLib.timeout_add(1200, lambda: sizes(bar if kind == "adw" else h) and False)
    if len(sys.argv) > 3: GLib.timeout_add(1500, lambda: mb.get_popover().popup() and False)
    w.set_title({"3": "GTK 3", "4": "GTK 4", "adw": "libadwaita"}[kind]); w.set_default_size(470, 620)
    w.show_all() if kind == "3" else w.present()
    GLib.timeout_add_seconds(int(sys.argv[2]) if len(sys.argv) > 2 else 60, app.quit)

app = (Adw if kind == "adw" else Gtk).Application(application_id=f"io.github.infidel.gallery{kind}", flags=Gio.ApplicationFlags.NON_UNIQUE); app.connect("activate", start); app.run([])
