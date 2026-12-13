// capturar_hdr.swift — captura una ventana por su título EN HDR (ScreenCaptureKit, hdrLocalDisplay): valores de coma
// flotante donde 1.0 = el blanco normal de la pantalla y lo que pasa de 1.0 es brillo HDR. Una captura normal
// (screencapture) de un vídeo HDR sale oscurecida y NO vale como referencia de color (preferencias → COLOR, 2026-12-13).
// Compilar: swiftc -O -o capturar_hdr capturar_hdr.swift. Uso: capturar_hdr SALIDA.raw TITULO → SALIDA.raw (+ .txt: w h fila bpp info)
import ScreenCaptureKit
import CoreImage
import AppKit
_ = NSApplication.shared
let out = CommandLine.arguments[1]
let content = try await SCShareableContent.excludingDesktopWindows(false, onScreenWindowsOnly: true)
guard let win = content.windows.first(where: { $0.frame.height > 300 && ($0.title ?? "") == CommandLine.arguments[2] }) else { print("sin ventana"); exit(2) }
let filter = SCContentFilter(desktopIndependentWindow: win)
let cfg = SCStreamConfiguration()
cfg.captureDynamicRange = .hdrLocalDisplay
cfg.width = Int(win.frame.width) * 2; cfg.height = Int(win.frame.height) * 2
cfg.showsCursor = false
let img: CGImage = try await withCheckedThrowingContinuation { c in
  SCScreenshotManager.captureImage(contentFilter: filter, configuration: cfg) { im, err in
    if let im = im { c.resume(returning: im) } else { c.resume(throwing: err ?? NSError(domain: "cap", code: 1)) }
  }
}
print("imagen", img.width, img.height, "bpc", img.bitsPerComponent, img.colorSpace?.name as Any)
let w = img.width, h = img.height
print("bpp", img.bitsPerPixel, "fila", img.bytesPerRow, "info", img.bitmapInfo.rawValue, "alpha", img.alphaInfo.rawValue)
let d = img.dataProvider!.data! as Data
try d.write(to: URL(fileURLWithPath: out))
try "\(w) \(h) \(img.bytesPerRow) \(img.bitsPerPixel) \(img.bitmapInfo.rawValue)".write(toFile: out + ".txt", atomically: true, encoding: .utf8)
print("EDR", NSScreen.main!.maximumExtendedDynamicRangeColorComponentValue)
