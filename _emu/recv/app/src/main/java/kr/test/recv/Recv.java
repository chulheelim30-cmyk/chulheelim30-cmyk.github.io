package kr.test.recv;
import android.app.Activity; import android.content.*; import android.net.Uri; import android.os.Bundle; import android.provider.OpenableColumns; import android.database.Cursor; import android.widget.*; import java.io.*;
public class Recv extends Activity {
  void put(String n, byte[] b) { try (FileOutputStream o = new FileOutputStream(new File(getExternalFilesDir(null), n))) { o.write(b); } catch (Exception e) { android.util.Log.e("RECV", "" + e); } }
  @Override protected void onCreate(Bundle s) { super.onCreate(s); TextView t = new TextView(this); t.setTextSize(20); setContentView(t);
    Intent i = getIntent(); StringBuilder r = new StringBuilder();
    if (Intent.ACTION_SEND.equals(i.getAction())) { r.append("mime=" + i.getType() + " text=" + i.getStringExtra(Intent.EXTRA_TEXT));
      Uri u = i.getParcelableExtra(Intent.EXTRA_STREAM);
      if (u != null) try { String n = "?"; try (Cursor c = getContentResolver().query(u, null, null, null, null)) { if (c != null && c.moveToFirst()) n = c.getString(c.getColumnIndexOrThrow(OpenableColumns.DISPLAY_NAME)); }
        ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[65536]; int k; try (InputStream in = getContentResolver().openInputStream(u)) { while ((k = in.read(b)) > 0) o.write(b, 0, k); }
        put("got.bin", o.toByteArray()); r.append(" file=" + n + " size=" + o.size() + " provType=" + getContentResolver().getType(u)); } catch (Exception e) { r.append(" FAIL " + e); }
      put("got.txt", r.toString().getBytes()); t.setText(r); } }
  @Override public void onWindowFocusChanged(boolean f) { if (!f || Intent.ACTION_SEND.equals(getIntent().getAction())) return;
    ClipData c = ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).getPrimaryClip(); if (c == null) { put("clip.txt", "EMPTY".getBytes()); return; }
    put("clip.txt", String.valueOf(c.getItemAt(0).getText()).getBytes()); put("clip.html", String.valueOf(c.getItemAt(0).getHtmlText()).getBytes()); }
}
