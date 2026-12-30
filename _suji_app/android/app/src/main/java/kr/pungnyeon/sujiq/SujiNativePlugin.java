package kr.pungnyeon.sujiq;

import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.print.SujiPdf;
import android.util.Base64;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import androidx.core.content.FileProvider;

import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

import java.io.File;
import java.io.FileOutputStream;
import java.nio.charset.StandardCharsets;

/*
 * 2026-12-30: 앱 화면(웹뷰)에는 window.print()와 navigator.share가 없어서 직접 연결.
 * print: 보고서 HTML → 안드로이드 인쇄 창(PDF로 저장 가능) / sharePdf: 보고서를 PDF 파일로 공유 / share: 글·엑셀 파일 공유 / copy: 표 복사
 */
@CapacitorPlugin(name = "SujiNative")
public class SujiNativePlugin extends Plugin {
    private WebView printView; // 인쇄가 끝나기 전에 사라지지 않게 붙잡아 둠

    @PluginMethod
    public void print(final PluginCall call) {
        final String html = call.getString("html");
        final String name = call.getString("name", "SuziQ 보고서");
        if (html == null || html.isEmpty()) { call.reject("html 필요", "ARGS"); return; }
        getActivity().runOnUiThread(() -> {
            try {
                final WebView w = new WebView(getActivity());
                w.getSettings().setJavaScriptEnabled(false);
                w.setWebViewClient(new WebViewClient() {
                    private boolean sent;
                    @Override
                    public void onPageFinished(WebView view, String url) {
                        if (sent) return;
                        sent = true;
                        try {
                            PrintManager pm = (PrintManager) getActivity().getSystemService(Context.PRINT_SERVICE);
                            pm.print(name, view.createPrintDocumentAdapter(name),
                                new PrintAttributes.Builder().setMediaSize(PrintAttributes.MediaSize.ISO_A4).build());
                            call.resolve();
                        } catch (Exception e) { call.reject("인쇄 창을 열지 못함", "PRINT", e); }
                    }
                });
                printView = w;
                w.loadDataWithBaseURL(null, html, "text/html", "UTF-8", null);
            } catch (Exception e) { call.reject("인쇄 준비 실패", "PRINT", e); }
        });
    }

    /** 보고서 HTML → PDF 파일 → 공유 창(카톡·메일 등) */
    @PluginMethod
    public void sharePdf(final PluginCall call) {
        final String html = call.getString("html");
        final String name = call.getString("name", "SuziQ_보고서");
        if (html == null || html.isEmpty()) { call.reject("html 필요", "ARGS"); return; }
        getActivity().runOnUiThread(() -> {
            try {
                final WebView w = new WebView(getActivity());
                w.getSettings().setJavaScriptEnabled(false);
                w.setWebViewClient(new WebViewClient() {
                    private boolean sent;
                    @Override
                    public void onPageFinished(WebView view, String url) {
                        if (sent) return;
                        sent = true;
                        try {
                            final File out = shareFile(name + ".pdf");
                            PrintAttributes at = new PrintAttributes.Builder().setMediaSize(PrintAttributes.MediaSize.ISO_A4)
                                .setResolution(new PrintAttributes.Resolution("pdf", "pdf", 300, 300)).setMinMargins(PrintAttributes.Margins.NO_MARGINS).build();
                            SujiPdf.write(view.createPrintDocumentAdapter(name), at, out, new SujiPdf.Done() {
                                @Override public void ok(File f) {
                                    try { send(f, "application/pdf", name); call.resolve(); }
                                    catch (Exception e) { call.reject("공유 창을 열지 못함", "SHARE", e); }
                                }
                                @Override public void fail(String why) { call.reject("PDF를 만들지 못함: " + why, "PDF"); }
                            });
                        } catch (Throwable e) { call.reject("PDF를 만들지 못함: " + e, "PDF"); }
                    }
                });
                printView = w;
                w.loadDataWithBaseURL(null, html, "text/html", "UTF-8", null);
            } catch (Exception e) { call.reject("PDF 준비 실패", "PDF", e); }
        });
    }

    /** 표 복사: 엑셀은 html 표를 칸으로 나눠 붙이고, 카톡·메모는 글을 쓴다 */
    @PluginMethod
    public void copy(final PluginCall call) {
        final String text = call.getString("text", "");
        final String html = call.getString("html");
        getActivity().runOnUiThread(() -> {
            try {
                ClipboardManager cm = (ClipboardManager) getContext().getSystemService(Context.CLIPBOARD_SERVICE);
                cm.setPrimaryClip(html == null ? ClipData.newPlainText("SuziQ", text) : ClipData.newHtmlText("SuziQ", text, html));
                call.resolve();
            } catch (Exception e) { call.reject("복사하지 못함", "COPY", e); }
        });
    }

    /** 글(text) 또는 파일(fileName + fileText·fileBase64 + mime) → 공유 창 */
    @PluginMethod
    public void share(final PluginCall call) {
        final String title = call.getString("title", "");
        final String fileName = call.getString("fileName");
        final String fileText = call.getString("fileText");
        final String fileBase64 = call.getString("fileBase64");
        try {
            if (fileName != null && (fileText != null || fileBase64 != null)) {
                File out = shareFile(fileName);
                try (FileOutputStream os = new FileOutputStream(out)) {
                    os.write(fileBase64 != null ? Base64.decode(fileBase64, Base64.DEFAULT) : fileText.getBytes(StandardCharsets.UTF_8));
                }
                send(out, call.getString("mime", "application/octet-stream"), title);
            } else {
                Intent i = new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, call.getString("text", "")).putExtra(Intent.EXTRA_SUBJECT, title);
                getActivity().startActivity(Intent.createChooser(i, title));
            }
            call.resolve();
        } catch (Exception e) { call.reject("공유 창을 열지 못함", "SHARE", e); }
    }

    // 보낼 파일 자리. 받는 앱이 늦게 읽을 수 있어 바로 지우지 않고 하루 지난 것만 지운다
    private File shareFile(String name) throws Exception {
        File dir = new File(getContext().getCacheDir(), "share");
        if (!dir.exists() && !dir.mkdirs()) throw new Exception("폴더를 만들지 못함");
        File[] old = dir.listFiles();
        if (old != null) for (File f : old) if (System.currentTimeMillis() - f.lastModified() > 86400000L) f.delete();
        return new File(dir, new File(name).getName());
    }

    private void send(File f, String mime, String title) {
        Uri uri = FileProvider.getUriForFile(getContext(), getContext().getPackageName() + ".fileprovider", f);
        // 글 형식(text/*)으로 보내면 카톡이 파일이 아니라 빈 글로 받는다 → 파일 형식으로만 보낸다
        Intent i = new Intent(Intent.ACTION_SEND).setType(mime).putExtra(Intent.EXTRA_STREAM, uri).putExtra(Intent.EXTRA_SUBJECT, title).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
        i.setClipData(ClipData.newRawUri(title, uri));
        getActivity().startActivity(Intent.createChooser(i, title).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION));
    }
}
