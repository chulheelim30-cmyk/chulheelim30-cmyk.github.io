package kr.pungnyeon.sujiq;

import android.content.ClipData;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.print.PrintAttributes;
import android.print.PrintManager;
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
 * print: 보고서 HTML → 안드로이드 인쇄 창(PDF로 저장 가능) / share: 글 또는 엑셀(csv) 파일 → 공유 창(카톡·메일 등)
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

    @PluginMethod
    public void share(final PluginCall call) {
        final String title = call.getString("title", "");
        final String text = call.getString("text", "");
        final String fileName = call.getString("fileName");
        final String fileText = call.getString("fileText");
        try {
            Intent send = new Intent(Intent.ACTION_SEND);
            if (fileName != null && fileText != null) {
                File dir = new File(getContext().getCacheDir(), "share");
                if (!dir.exists() && !dir.mkdirs()) { call.reject("폴더를 만들지 못함", "FILE"); return; }
                File[] old = dir.listFiles();
                if (old != null) for (File f : old) f.delete();
                File out = new File(dir, new File(fileName).getName());
                try (FileOutputStream os = new FileOutputStream(out)) { os.write(fileText.getBytes(StandardCharsets.UTF_8)); }
                Uri uri = FileProvider.getUriForFile(getContext(), getContext().getPackageName() + ".fileprovider", out);
                send.setType("text/csv").putExtra(Intent.EXTRA_STREAM, uri).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                send.setClipData(ClipData.newRawUri(title, uri));
            } else {
                send.setType("text/plain").putExtra(Intent.EXTRA_TEXT, text);
            }
            send.putExtra(Intent.EXTRA_SUBJECT, title);
            Intent pick = Intent.createChooser(send, title).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
            getActivity().startActivity(pick);
            call.resolve();
        } catch (Exception e) { call.reject("공유 창을 열지 못함", "SHARE", e); }
    }
}
