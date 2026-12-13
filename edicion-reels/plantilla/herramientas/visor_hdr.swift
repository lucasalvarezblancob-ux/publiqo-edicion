// visor_hdr.swift — pinta un vídeo parado en el instante T con AVPlayerLayer: el mismo motor que QuickTime, HDR incluido,
// pero en una ventana propia (no toca QuickTime ni choca con otra sesión que lo esté usando).
// Compilar: swiftc -O -o visor_hdr visor_hdr.swift   (captura_hdr.sh lo hace solo). Uso: visor_hdr RUTA T TITULO [X Y]
// Ventana 492×872 pt, sin bordes, siempre encima; se cierra sola a los 40 s.
import AppKit
import AVFoundation
let a = CommandLine.arguments
let url = URL(fileURLWithPath: a[1]); let t = Double(a[2])!; let titulo = a[3]
let x = a.count > 4 ? Double(a[4])! : 900, y = a.count > 5 ? Double(a[5])! : 80
let app = NSApplication.shared
app.setActivationPolicy(.accessory)
let win = NSWindow(contentRect: NSRect(x: x, y: y, width: 492, height: 872), styleMask: [.borderless], backing: .buffered, defer: false)
win.title = titulo; win.level = .floating; win.backgroundColor = .black
let v = NSView(frame: NSRect(x: 0, y: 0, width: 492, height: 872)); v.wantsLayer = true
let player = AVPlayer(url: url)
let layer = AVPlayerLayer(player: player); layer.frame = v.bounds; layer.videoGravity = .resizeAspect
v.layer!.addSublayer(layer); win.contentView = v
win.orderFrontRegardless()
player.isMuted = true
player.seek(to: CMTime(seconds: t, preferredTimescale: 600), toleranceBefore: .zero, toleranceAfter: .zero) { _ in print("listo", CMTimeGetSeconds(player.currentTime())); fflush(stdout) }
DispatchQueue.main.asyncAfter(deadline: .now() + 40) { exit(0) }
app.run()
