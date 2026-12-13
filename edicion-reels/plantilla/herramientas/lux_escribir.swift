// Copia vídeo y audio sin recodificar y añade la pista de datos «scene-illuminance» (milli-lux, un valor por fotograma a 30 fps).
// Uso: lux_escribir ENTRADA.mov LUX.txt SALIDA.mov
import AVFoundation
let a = CommandLine.arguments
let asset = AVURLAsset(url: URL(fileURLWithPath: a[1]))
let valores = try String(contentsOfFile: a[2], encoding: .utf8).split(separator: "\n").compactMap { UInt32($0) }
let salida = URL(fileURLWithPath: a[3]); try? FileManager.default.removeItem(at: salida)
let w = try AVAssetWriter(outputURL: salida, fileType: .mov); w.shouldOptimizeForNetworkUse = true
let reader = try AVAssetReader(asset: asset)
var pares: [(AVAssetReaderTrackOutput, AVAssetWriterInput)] = []
var vIn: AVAssetWriterInput? = nil
for tipo in [AVMediaType.video, AVMediaType.audio] {
  for tr in try await asset.loadTracks(withMediaType: tipo) {
    let fd = try await tr.load(.formatDescriptions).first
    let o = AVAssetReaderTrackOutput(track: tr, outputSettings: nil); reader.add(o)
    let i = AVAssetWriterInput(mediaType: tipo, outputSettings: nil, sourceFormatHint: fd); i.expectsMediaDataInRealTime = false
    if tipo == .video { i.transform = try await tr.load(.preferredTransform); vIn = i }
    w.add(i); pares.append((o, i))
  }
}
let ID = "mdta/com.apple.quicktime.scene-illuminance", TIPO = "com.apple.quicktime.milli-lux"
if !CMMetadataDataTypeRegistryDataTypeIsRegistered(TIPO as CFString) {
  CMMetadataDataTypeRegistryRegisterDataType(TIPO as CFString, description: "milli lux" as CFString, conformingDataTypes: [kCMMetadataBaseDataType_UInt32] as CFArray)
}
let spec: [String: Any] = [kCMMetadataFormatDescriptionMetadataSpecificationKey_Identifier as String: ID, kCMMetadataFormatDescriptionMetadataSpecificationKey_DataType as String: TIPO]
var mfd: CMFormatDescription? = nil
CMMetadataFormatDescriptionCreateWithMetadataSpecifications(allocator: kCFAllocatorDefault, metadataType: kCMMetadataFormatType_Boxed, metadataSpecifications: [spec] as CFArray, formatDescriptionOut: &mfd)
let mIn = AVAssetWriterInput(mediaType: .metadata, outputSettings: nil, sourceFormatHint: mfd); mIn.expectsMediaDataInRealTime = false
let ad = AVAssetWriterInputMetadataAdaptor(assetWriterInput: mIn)
// «rndr» (render metadata): así enlaza el iPhone esta pista con el vídeo; con «cdsc» los reproductores no la usan
if let v = vIn { mIn.addTrackAssociation(withTrackOf: v, type: "rndr") }
w.add(mIn)
reader.startReading(); w.startWriting(); w.startSession(atSourceTime: .zero)
// Las tres pistas se escriben a la vez (cada una cuando el escritor la pide): de una en una, el escritor se queda
// esperando a las otras pistas para intercalar y un archivo largo no termina nunca.
let grupo = DispatchGroup()
for (n, (o, i)) in pares.enumerated() {
  grupo.enter()
  i.requestMediaDataWhenReady(on: DispatchQueue(label: "pista\(n)")) {
    while i.isReadyForMoreMediaData {
      if let sb = o.copyNextSampleBuffer() {
        if !i.append(sb) { print("fallo al añadir muestra:", w.error as Any); exit(1) }
      } else { i.markAsFinished(); grupo.leave(); return }
    }
  }
}
var k = 0
grupo.enter()
mIn.requestMediaDataWhenReady(on: DispatchQueue(label: "lux")) {
  while mIn.isReadyForMoreMediaData {
    if k >= valores.count { mIn.markAsFinished(); grupo.leave(); return }
    let it = AVMutableMetadataItem(); it.identifier = AVMetadataIdentifier(rawValue: ID); it.dataType = TIPO; it.value = NSNumber(value: valores[k])
    let g = AVTimedMetadataGroup(items: [it], timeRange: CMTimeRange(start: CMTime(value: CMTimeValue(k), timescale: 30), duration: CMTime(value: 1, timescale: 30)))
    if !ad.append(g) { print("fallo al añadir lux:", w.error as Any); exit(1) }
    k += 1
  }
}
await withCheckedContinuation { (c: CheckedContinuation<Void, Never>) in grupo.notify(queue: .global()) { c.resume() } }
await w.finishWriting()
// Al reordenar el archivo (shouldOptimizeForNetworkUse) el escritor deja al lado un temporal «SALIDA.sb-…» del tamaño
// del vídeo y no lo borra (visto el 2026-12-13): se quita aquí.
let carpeta = salida.deletingLastPathComponent(), prefijo = salida.lastPathComponent + ".sb-"
for n in (try? FileManager.default.contentsOfDirectory(atPath: carpeta.path)) ?? [] where n.hasPrefix(prefijo) {
  try? FileManager.default.removeItem(at: carpeta.appendingPathComponent(n))
}
print(w.status == .completed ? "ok \(valores.count) valores" : "ERROR \(String(describing: w.error))")
