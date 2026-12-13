// Lee la pista de datos «scene-illuminance» (milli-lux) de un vídeo del iPhone: una línea por muestra "t valor".
import AVFoundation
let url = URL(fileURLWithPath: CommandLine.arguments[1])
let asset = AVURLAsset(url: url)
let tracks = try await asset.loadTracks(withMediaType: .metadata)
for tr in tracks {
  let fds = try await tr.load(.formatDescriptions)
  var ids: [String] = []
  for fd in fds { if let l = CMMetadataFormatDescriptionGetIdentifiers(fd) as? [String] { ids += l } }
  guard ids.contains(where: { $0.contains("scene-illuminance") }) else { continue }
  FileHandle.standardError.write("pista \(tr.trackID): \(ids)\n".data(using: .utf8)!)
  for fd in fds { FileHandle.standardError.write("\(fd)\n".data(using: .utf8)!) }
  let reader = try AVAssetReader(asset: asset)
  let out = AVAssetReaderTrackOutput(track: tr, outputSettings: nil)
  reader.add(out)
  let ad = AVAssetReaderOutputMetadataAdaptor(assetReaderTrackOutput: out)
  reader.startReading()
  var n = 0
  while let g = ad.nextTimedMetadataGroup() {
    for it in g.items {
      let v = try await it.load(.value)
      let dt = it.dataType
      if n < 2 { FileHandle.standardError.write("  id \(it.identifier?.rawValue ?? "?") tipo \(dt ?? "?") valor \(String(describing: v)) dur \(g.timeRange.duration.seconds)\n".data(using: .utf8)!) }
      print(String(format: "%.5f", g.timeRange.start.seconds), (v as? NSNumber)?.stringValue ?? "\(String(describing: v))")
    }
    n += 1
  }
}
