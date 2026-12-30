package android.print;

import android.os.CancellationSignal;
import android.os.ParcelFileDescriptor;

import java.io.File;

/* 인쇄 창 없이 PDF 파일을 만든다. 콜백 생성자가 이 패키지에서만 보여 여기 둔다 (2026-12-30) */
public class SujiPdf {
    public interface Done { void ok(File f); void fail(String why); }

    public static void write(final PrintDocumentAdapter a, PrintAttributes at, final File out, final Done done) {
        a.onStart();
        a.onLayout(null, at, new CancellationSignal(), new PrintDocumentAdapter.LayoutResultCallback() {
            @Override public void onLayoutFailed(CharSequence e) { done.fail("layout " + e); }
            @Override public void onLayoutFinished(PrintDocumentInfo info, boolean changed) {
                try {
                    final ParcelFileDescriptor fd = ParcelFileDescriptor.open(out, ParcelFileDescriptor.MODE_CREATE | ParcelFileDescriptor.MODE_TRUNCATE | ParcelFileDescriptor.MODE_READ_WRITE);
                    a.onWrite(new PageRange[] { PageRange.ALL_PAGES }, fd, new CancellationSignal(), new PrintDocumentAdapter.WriteResultCallback() {
                        private void end() { try { fd.close(); } catch (Exception ignored) { } a.onFinish(); }
                        @Override public void onWriteFinished(PageRange[] pages) { end(); if (out.length() > 0) done.ok(out); else done.fail("empty"); }
                        @Override public void onWriteFailed(CharSequence e) { end(); done.fail("write " + e); }
                    });
                } catch (Exception e) { done.fail(String.valueOf(e)); }
            }
        }, null);
    }
}
