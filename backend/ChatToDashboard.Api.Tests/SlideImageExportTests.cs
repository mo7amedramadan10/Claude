using System.Text;
using ChatToDashboard.Api.Export;
using ChatToDashboard.Api.Presentations;
using ChatToDashboard.Api.Rendering;
using DocumentFormat.OpenXml.Packaging;
using Xunit;

namespace ChatToDashboard.Api.Tests;

public class SlideImageExportTests
{
    // صورة JPEG وهمية (البنّاءان لا يفكّان الصورة؛ يكفي أن تُضمَّن كما هي بأبعادها المعلنة).
    private static RenderedImage Img(int i) => new(new byte[] { 0xFF, 0xD8, 0xFF, 0xE0, (byte)i, 0xFF, 0xD9 }, 2560, 1440, i);

    [Fact]
    public void Pptx_HasOneFullBleedPicturePerSlide()
    {
        var bytes = SlideImageExport.BuildPptx(new[] { Img(0), Img(1), Img(2) }, "عرض");
        using var doc = PresentationDocument.Open(new MemoryStream(bytes), false);
        var part = doc.PresentationPart!;
        Assert.Equal(3, part.SlideParts.Count());
        var size = part.Presentation.SlideSize!;
        Assert.Equal(12192000, size.Cx!.Value);
        Assert.Equal(6858000, size.Cy!.Value);
        foreach (var s in part.SlideParts)
        {
            Assert.Single(s.ImageParts);
            var ext = s.Slide.Descendants<DocumentFormat.OpenXml.Drawing.Extents>().Last();
            Assert.Equal(12192000L, ext.Cx!.Value);
            Assert.Equal(6858000L, ext.Cy!.Value);
        }
    }

    [Fact]
    public void Pdf_HasPagePerImage_AndValidXref()
    {
        var bytes = SlideImageExport.BuildPdf(new[] { Img(0), Img(1) });
        var text = Encoding.Latin1.GetString(bytes);
        Assert.StartsWith("%PDF-1.4", text);
        Assert.Contains("/Count 2", text);
        Assert.Equal(2, System.Text.RegularExpressions.Regex.Matches(text, "/Filter /DCTDecode").Count);
        Assert.Contains("/MediaBox [0 0 960 540]", text);
        // جدول المراجع يشير إلى بدايات الكائنات فعلًا.
        var xref = int.Parse(System.Text.RegularExpressions.Regex.Match(text, @"startxref\n(\d+)").Groups[1].Value);
        Assert.StartsWith("xref", text[xref..]);
        var first = int.Parse(text.Substring(text.IndexOf("f \n", xref, StringComparison.Ordinal) + 3, 10));
        Assert.StartsWith("1 0 obj", text[first..]);
    }

    [Fact]
    public void PagedKind_DetectsSlidesAndMotion_NotPlainPages()
    {
        Assert.Equal("slides", PresentationSlideExportService.PagedKind("<body><section class=\"slide\">a</section><section class=\"slide\">b</section></body>"));
        Assert.Equal("motion", PresentationSlideExportService.PagedKind("<body><div data-jeem-motion><section class=\"jm-scene\" data-slide>a</section><section class=\"jm-scene\" data-slide>b</section></div></body>"));
        Assert.Null(PresentationSlideExportService.PagedKind("<body><h1>تقرير</h1><p>نص</p></body>"));
        // حركة مُضمَّنة داخل شريحة لا تجعل العرض «حركة».
        Assert.Equal("slides", PresentationSlideExportService.PagedKind("<body><section class=\"slide\"><div data-jeem-motion-embed><div data-jeem-motion><section class=\"jm-scene\">x</section></div></div></section><section class=\"slide\">b</section></body>"));
    }
}
