#!/usr/bin/env swift
//
// Generates the 1200x630 Open Graph / Twitter preview images for all 5 locales:
//   website/assets/og-en.png, og-zh.png, og-zh-hant.png, og-ja.png, og-ko.png
//
// Usage: swift website/tools/generate_og_images.swift [repo-root]
//

import AppKit
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

let rootURL = URL(fileURLWithPath: CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : FileManager.default.currentDirectoryPath)
let outDir = rootURL.appendingPathComponent("website/assets")

func nsColor(_ hex: UInt32, _ alpha: CGFloat = 1) -> NSColor {
    NSColor(srgbRed: CGFloat((hex >> 16) & 0xFF) / 255.0,
            green: CGFloat((hex >> 8) & 0xFF) / 255.0,
            blue: CGFloat(hex & 0xFF) / 255.0,
            alpha: alpha)
}
func cgColor(_ hex: UInt32, _ alpha: CGFloat = 1) -> CGColor { nsColor(hex, alpha).cgColor }

func serifFont(_ size: CGFloat, lang: String) -> NSFont {
    switch lang {
    case "zh-Hans":
        if let f = NSFont(name: "STSongti-SC-Bold", size: size) { return f }
    case "zh-Hant":
        if let f = NSFont(name: "STSongti-TC-Bold", size: size) { return f }
    case "ja":
        if let f = NSFont(name: "HiraMinProN-W6", size: size) { return f }
    case "ko":
        if let f = NSFont(name: "NanumMyeongjoBold", size: size) { return f }
    default:
        break
    }
    let base = NSFont.systemFont(ofSize: size, weight: .bold)
    if let d = base.fontDescriptor.withDesign(.serif), let f = NSFont(descriptor: d, size: size) { return f }
    return base
}

func sansFont(_ size: CGFloat, weight: NSFont.Weight = .medium, lang: String) -> NSFont {
    let name: String?
    switch lang {
    case "zh-Hans": name = weight == .medium ? "PingFangSC-Medium" : "PingFangSC-Semibold"
    case "zh-Hant": name = weight == .medium ? "PingFangTC-Medium" : "PingFangTC-Semibold"
    case "ja": name = weight == .medium ? "HiraginoSans-W5" : "HiraginoSans-W6"
    case "ko": name = weight == .medium ? "AppleSDGothicNeo-Medium" : "AppleSDGothicNeo-Bold"
    default: name = nil
    }
    if let name, let f = NSFont(name: name, size: size) { return f }
    return NSFont.systemFont(ofSize: size, weight: weight)
}

func drawText(_ text: String, font: NSFont, color: NSColor, x: CGFloat, top: CGFloat, width: CGFloat, context: CGContext, kern: CGFloat = 0) {
    let style = NSMutableParagraphStyle()
    style.alignment = .left
    style.lineSpacing = 0
    var attrs: [NSAttributedString.Key: Any] = [.font: font, .foregroundColor: color, .paragraphStyle: style]
    if kern != 0 { attrs[.kern] = kern }
    let attr = NSAttributedString(string: text, attributes: attrs)
    attr.draw(with: CGRect(x: x, y: top, width: width, height: 400),
              options: [.usesLineFragmentOrigin, .usesFontLeading], context: nil)
}

struct OGCopy {
    let lang: String
    let file: String
    let headline: String
    let sub: String
    let pill: String
}

let copies: [OGCopy] = [
    OGCopy(lang: "en", file: "og-en.png",
           headline: "Master Every Chinese\nStroke with Ink & Precision",
           sub: "Guided stroke order · Apple Pencil tracing\nPrintable A4 copybooks · Local AI & MCP bridge",
           pill: "iOS & iPadOS · Offline · No Ads"),
    OGCopy(lang: "zh-Hans", file: "og-zh.png",
           headline: "一笔一画，写好\n每一个汉字",
           sub: "笔顺动画 · Apple Pencil 临摹 · 可打印 A4 字帖\n本地 AI 与 MCP 桥接 · 离线可用",
           pill: "iOS 与 iPadOS · 离线可用 · 无广告"),
    OGCopy(lang: "zh-Hant", file: "og-zh-hant.png",
           headline: "一筆一畫，寫好\n每一個漢字",
           sub: "筆順動畫 · Apple Pencil 臨摹 · 可列印 A4 字帖\n本機 AI 與 MCP 橋接 · 離線可用",
           pill: "iOS 與 iPadOS · 離線可用 · 無廣告"),
    OGCopy(lang: "ja", file: "og-ja.png",
           headline: "一画ずつ、美しく\n漢字を書く",
           sub: "筆順アニメーション · Apple Pencil なぞり書き\n印刷できる A4 練習帳 · ローカル AI・MCP ブリッジ",
           pill: "iOS & iPadOS · オフライン · 広告なし"),
    OGCopy(lang: "ko", file: "og-ko.png",
           headline: "한 획 한 획\n바르게 쓰는 한자",
           sub: "필순 애니메이션 · Apple Pencil 따라쓰기\n인쇄용 A4 연습장 · 로컬 AI·MCP 브리지",
           pill: "iOS & iPadOS · 오프라인 · 광고 없음"),
]

let W = 1200
let H = 630
let vermilion: UInt32 = 0xD94E34
let ink: UInt32 = 0x1E1E1E
let muted: UInt32 = 0x6B6560
let body: UInt32 = 0x4A443D
let paper: UInt32 = 0xFAF8F5
let pillFill: UInt32 = 0xFDECE8
let pillInk: UInt32 = 0x9A2B17

func render(_ copy: OGCopy) -> CGImage? {
    let space = CGColorSpace(name: CGColorSpace.sRGB)!
    guard let ctx = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: 0,
                              space: space, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { return nil }
    ctx.interpolationQuality = .high
    ctx.translateBy(x: 0, y: CGFloat(H))
    ctx.scaleBy(x: 1, y: -1)
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(cgContext: ctx, flipped: true)

    // Background + top bar.
    ctx.setFillColor(cgColor(paper))
    ctx.fill(CGRect(x: 0, y: 0, width: CGFloat(W), height: CGFloat(H)))
    ctx.setFillColor(cgColor(vermilion))
    ctx.fill(CGRect(x: 0, y: 0, width: CGFloat(W), height: 8))

    // Soft pink disc on the right.
    ctx.setFillColor(cgColor(0xFCE9E4))
    ctx.fillEllipse(in: CGRect(x: 760, y: 74, width: 456, height: 456))

    // Brand mark: rounded square with dashed cross and 文.
    let mark = CGRect(x: 78, y: 78, width: 66, height: 66)
    let markPath = CGPath(roundedRect: mark, cornerWidth: 12, cornerHeight: 12, transform: nil)
    ctx.addPath(markPath)
    ctx.setFillColor(cgColor(0xFFFFFF))
    ctx.fillPath()
    ctx.addPath(markPath)
    ctx.setStrokeColor(cgColor(vermilion))
    ctx.setLineWidth(2)
    ctx.strokePath()
    ctx.saveGState()
    ctx.setStrokeColor(cgColor(vermilion, 0.35))
    ctx.setLineWidth(1.2)
    ctx.setLineDash(phase: 0, lengths: [4, 4])
    ctx.move(to: CGPoint(x: mark.midX, y: mark.minY + 8))
    ctx.addLine(to: CGPoint(x: mark.midX, y: mark.maxY - 8))
    ctx.move(to: CGPoint(x: mark.minX + 8, y: mark.midY))
    ctx.addLine(to: CGPoint(x: mark.maxX - 8, y: mark.midY))
    ctx.strokePath()
    ctx.restoreGState()
    drawText("文", font: serifFont(34, lang: "zh-Hans"), color: nsColor(ink),
             x: mark.minX + 8, top: mark.minY + 13, width: 60, context: ctx)

    // Wordmark.
    drawText("InkGrid", font: serifFont(44, lang: "en"), color: nsColor(ink),
             x: 164, top: 86, width: 260, context: ctx)
    drawText("墨格", font: serifFont(44, lang: "zh-Hans"), color: nsColor(muted),
             x: 346, top: 86, width: 200, context: ctx)

    // Headline.
    let isCJK = copy.lang != "en"
    let hFont = serifFont(isCJK ? 66 : 52, lang: copy.lang)
    drawText(copy.headline, font: hFont, color: nsColor(ink),
             x: 78, top: isCJK ? 198 : 226, width: 760, context: ctx, kern: isCJK ? 1.5 : 0)

    // Sub copy.
    let sFont = sansFont(isCJK ? 25 : 24, weight: .medium, lang: copy.lang)
    drawText(copy.sub, font: sFont, color: nsColor(body),
             x: 78, top: 372, width: 780, context: ctx)

    // Pill.
    let pFont = serifFont(isCJK ? 23 : 22, lang: copy.lang)
    let pAttr = NSAttributedString(string: copy.pill, attributes: [.font: pFont, .foregroundColor: nsColor(pillInk)])
    let pW = pAttr.size().width
    let pillRect = CGRect(x: 78, y: 486, width: pW + 44, height: 44)
    let pillPath = CGPath(roundedRect: pillRect, cornerWidth: 22, cornerHeight: 22, transform: nil)
    ctx.addPath(pillPath)
    ctx.setFillColor(cgColor(pillFill))
    ctx.fillPath()
    ctx.addPath(pillPath)
    ctx.setStrokeColor(cgColor(vermilion, 0.55))
    ctx.setLineWidth(1.2)
    ctx.strokePath()
    drawText(copy.pill, font: pFont, color: nsColor(pillInk),
             x: 100, top: 494, width: pW + 20, context: ctx)

    // Practice card.
    let card = CGRect(x: 832, y: 122, width: 296, height: 368)
    let cardPath = CGPath(roundedRect: card, cornerWidth: 26, cornerHeight: 26, transform: nil)
    ctx.saveGState()
    ctx.setShadow(offset: CGSize(width: 0, height: 14), blur: 26, color: cgColor(0x3A2618, 0.12))
    ctx.setFillColor(cgColor(0xFFFFFF))
    ctx.addPath(cardPath)
    ctx.fillPath()
    ctx.restoreGState()
    // Bottom lip shadow.
    let lip = CGRect(x: 842, y: 484, width: 276, height: 14)
    ctx.setFillColor(cgColor(0xE3DBD1))
    ctx.addPath(CGPath(roundedRect: lip, cornerWidth: 7, cornerHeight: 7, transform: nil))
    ctx.fillPath()

    // Dashed cross inside the card.
    ctx.saveGState()
    ctx.setStrokeColor(cgColor(vermilion, 0.30))
    ctx.setLineWidth(1.4)
    ctx.setLineDash(phase: 0, lengths: [6, 6])
    ctx.move(to: CGPoint(x: card.midX, y: card.minY + 42))
    ctx.addLine(to: CGPoint(x: card.midX, y: card.maxY - 42))
    ctx.move(to: CGPoint(x: card.minX + 46, y: card.midY))
    ctx.addLine(to: CGPoint(x: card.maxX - 46, y: card.midY))
    ctx.strokePath()
    ctx.restoreGState()

    drawText("汉", font: serifFont(206, lang: "zh-Hans"), color: nsColor(ink),
             x: card.minX + 24, top: card.minY + 72, width: card.width - 40, context: ctx)

    let image = ctx.makeImage()
    NSGraphicsContext.restoreGraphicsState()
    return image
}

func writePNG(_ image: CGImage, to url: URL) -> Bool {
    let space = CGColorSpace(name: CGColorSpace.sRGB)!
    guard let ctx = CGContext(data: nil, width: W, height: H, bitsPerComponent: 8, bytesPerRow: 0,
                              space: space, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { return false }
    ctx.draw(image, in: CGRect(x: 0, y: 0, width: CGFloat(W), height: CGFloat(H)))
    guard let out = ctx.makeImage(),
          let dest = CGImageDestinationCreateWithURL(url as CFURL, UTType.png.identifier as CFString, 1, nil) else { return false }
    CGImageDestinationAddImage(dest, out, nil)
    return CGImageDestinationFinalize(dest)
}

var count = 0
for copy in copies {
    guard let image = render(copy) else { continue }
    let url = outDir.appendingPathComponent(copy.file)
    if writePNG(image, to: url) { count += 1 } else { fputs("Failed \(url.path)\n", stderr) }
}
print("Generated \(count) OG images in \(outDir.path)")
