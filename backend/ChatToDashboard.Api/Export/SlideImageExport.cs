using System.Globalization;
using System.Text;
using ChatToDashboard.Api.Rendering;
using DocumentFormat.OpenXml.Packaging;
using A = DocumentFormat.OpenXml.Drawing;
using P = DocumentFormat.OpenXml.Presentation;

namespace ChatToDashboard.Api.Export;

/// <summary>
/// تصدير الشرائح «بتصميمها»: كل شريحة صورة JPEG التقطها متصفح الخادم (<see cref="PageRenderService"/>) تُوضع ملء الشريحة في
/// ملف PowerPoint أو ملء الصفحة في PDF. الثمن الواعي: النص داخل الصورة لا يُعدَّل في PowerPoint — المقابل مطابقة تامة للتصميم.
/// </summary>
public static class SlideImageExport
{
    /// <summary>ملف PowerPoint: شريحة لكل صورة بمقاس الصورة الأولى (العرض 13.333 بوصة) والصورة تملؤها.</summary>
    public static byte[] BuildPptx(IReadOnlyList<RenderedImage> images, string title)
    {
        if (images.Count == 0) throw new ArgumentException("لا صور للتصدير.", nameof(images));
        var cx = PptxBuilder.SlideWidth;
        var cy = (long)Math.Round(cx * (double)images[0].Height / Math.Max(1, images[0].Width));
        using var stream = new MemoryStream();
        using (var doc = PresentationDocument.Create(stream, DocumentFormat.OpenXml.PresentationDocumentType.Presentation))
        {
            var part = doc.AddPresentationPart();
            part.Presentation = new P.Presentation();
            var master = PptxBuilder.CreateSlideMaster(part);
            var layout = master.SlideLayoutParts.First();
            var ids = new P.SlideIdList();
            uint slideId = 256;
            for (var i = 0; i < images.Count; i++)
            {
                var img = images[i];
                var slide = PptxBuilder.NewSlidePart(part, layout);
                var imagePart = slide.AddImagePart(ImagePartType.Jpeg);
                using (var s = new MemoryStream(img.Bytes)) imagePart.FeedData(s);
                // الصورة تُحتوى في الشريحة بنسبتها (كل الشرائح بالنسبة نفسها عادةً فتملؤها تمامًا).
                var k = Math.Min((double)cx / Math.Max(1, img.Width), (double)cy / Math.Max(1, img.Height));
                long w = (long)Math.Round(img.Width * k), h = (long)Math.Round(img.Height * k);
                var name = string.Create(CultureInfo.InvariantCulture, $"{title} — {i + 1}");
                slide.Slide.CommonSlideData!.ShapeTree!.Append(new P.Picture(
                    new P.NonVisualPictureProperties(
                        new P.NonVisualDrawingProperties { Id = 2, Name = "Slide image", Description = name },
                        new P.NonVisualPictureDrawingProperties(new A.PictureLocks { NoChangeAspect = true }),
                        new P.ApplicationNonVisualDrawingProperties()),
                    new P.BlipFill(new A.Blip { Embed = slide.GetIdOfPart(imagePart) }, new A.Stretch(new A.FillRectangle())),
                    new P.ShapeProperties(
                        new A.Transform2D(new A.Offset { X = (cx - w) / 2, Y = (cy - h) / 2 }, new A.Extents { Cx = w, Cy = h }),
                        new A.PresetGeometry(new A.AdjustValueList()) { Preset = A.ShapeTypeValues.Rectangle })));
                ids.Append(new P.SlideId { Id = slideId++, RelationshipId = part.GetIdOfPart(slide) });
            }
            part.Presentation.Append(new P.SlideMasterIdList(new P.SlideMasterId { Id = 2147483648U, RelationshipId = part.GetIdOfPart(master) }));
            part.Presentation.Append(ids);
            part.Presentation.Append(new P.SlideSize { Cx = (int)cx, Cy = (int)cy });
            part.Presentation.Append(new P.NotesSize { Cx = 6858000, Cy = 9144000 });
            part.Presentation.Save();
        }
        return stream.ToArray();
    }

    /// <summary>ملف PDF بلا مكتبة: صفحة لكل صورة بنسبتها (العرض 960 نقطة) والصورة JPEG كما هي (DCTDecode).</summary>
    public static byte[] BuildPdf(IReadOnlyList<RenderedImage> images)
    {
        if (images.Count == 0) throw new ArgumentException("لا صور للتصدير.", nameof(images));
        using var ms = new MemoryStream();
        var offsets = new List<long> { 0 };   // الكائن 0 محجوز
        void Raw(string s) { var b = Encoding.ASCII.GetBytes(s); ms.Write(b, 0, b.Length); }
        void Begin() { offsets.Add(ms.Position); Raw(string.Create(CultureInfo.InvariantCulture, $"{offsets.Count - 1} 0 obj\n")); }
        static string N(double v) => v.ToString("0.##", CultureInfo.InvariantCulture);

        Raw("%PDF-1.4\n%âãÏÓ\n".Replace("âãÏÓ", "\x7f\x7f\x7f\x7f"));
        // 1 = الفهرس، 2 = شجرة الصفحات، ثم لكل صورة: صفحة، محتوى، صورة.
        var kids = string.Join(" ", Enumerable.Range(0, images.Count).Select(i => string.Create(CultureInfo.InvariantCulture, $"{3 + i * 3} 0 R")));
        Begin(); Raw("<< /Type /Catalog /Pages 2 0 R >>\nendobj\n");
        Begin(); Raw(string.Create(CultureInfo.InvariantCulture, $"<< /Type /Pages /Count {images.Count} /Kids [{kids}] >>\nendobj\n"));
        for (var i = 0; i < images.Count; i++)
        {
            var img = images[i];
            const double pw = 960;
            var ph = pw * img.Height / Math.Max(1, img.Width);
            int pageObj = 3 + i * 3, contentObj = pageObj + 1, imageObj = pageObj + 2;
            Begin(); Raw(string.Create(CultureInfo.InvariantCulture, $"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {N(pw)} {N(ph)}] /Resources << /XObject << /Im0 {imageObj} 0 R >> >> /Contents {contentObj} 0 R >>\nendobj\n"));
            var content = $"q {N(pw)} 0 0 {N(ph)} 0 0 cm /Im0 Do Q";
            Begin(); Raw(string.Create(CultureInfo.InvariantCulture, $"<< /Length {content.Length} >>\nstream\n{content}\nendstream\nendobj\n"));
            Begin(); Raw(string.Create(CultureInfo.InvariantCulture, $"<< /Type /XObject /Subtype /Image /Width {img.Width} /Height {img.Height} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length {img.Bytes.Length} >>\nstream\n"));
            ms.Write(img.Bytes, 0, img.Bytes.Length);
            Raw("\nendstream\nendobj\n");
        }
        var xref = ms.Position;
        Raw(string.Create(CultureInfo.InvariantCulture, $"xref\n0 {offsets.Count}\n0000000000 65535 f \n"));
        for (var i = 1; i < offsets.Count; i++) Raw(offsets[i].ToString("D10", CultureInfo.InvariantCulture) + " 00000 n \n");
        Raw(string.Create(CultureInfo.InvariantCulture, $"trailer\n<< /Size {offsets.Count} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n"));
        return ms.ToArray();
    }
}
