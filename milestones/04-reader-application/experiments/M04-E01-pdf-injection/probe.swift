// AI author: Codex (OpenAI). PDFKit annotation hit-test; no screen-reader or UI claim.
import Foundation
import PDFKit
import AppKit

guard CommandLine.arguments.count == 2,
      let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1])),
      let page = doc.page(at: 0) else { exit(1) }

let highlights = page.annotations.filter { $0.type == "Highlight" }
guard highlights.count == 2 else { exit(1) }
for i in highlights.indices {
    let annotation = highlights[i]
    let point = CGPoint(x: annotation.bounds.midX, y: annotation.bounds.midY)
    guard let hit = page.annotation(at: point), hit.type == "Highlight",
          hit.contents == annotation.contents, let body = hit.contents else { exit(1) }
    print("Hit formula note \(i + 1) via PDFKit at \(point): \(body)")
}
