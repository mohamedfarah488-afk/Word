<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>محول المستندات الاحترافي</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, sans-serif; background: #f0f2f5; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .card { background: white; padding: 30px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); width: 450px; text-align: center; }
        h1 { color: #1a73e8; font-size: 24px; }
        .form-group { margin-bottom: 20px; text-align: right; }
        label { display: block; margin-bottom: 8px; font-weight: bold; color: #555; }
        select, input[type="file"] { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 8px; box-sizing: border-box; }
        button { background: #1a73e8; color: white; border: none; padding: 12px 25px; border-radius: 8px; cursor: pointer; font-size: 16px; width: 100%; transition: 0.3s; }
        button:hover { background: #1557b0; }
        .footer { margin-top: 20px; font-size: 12px; color: #888; }
    </style>
</head>
<body>

<div class="card">
    <h1>محول PDF و Word الذكي</h1>
    <p>يدعم اللغة العربية بدقة متناهية</p>
    
    <form action="/convert" method="post" enctype="multipart/form-data">
        <div class="form-group">
            <label>اختر نوع التحويل:</label>
            <select name="direction">
                <option value="docx-to-pdf">من Word إلى PDF</option>
                <option value="pdf-to-docx">من PDF إلى Word</option>
            </select>
        </div>

        <div class="form-group">
            <label>اختر الملف:</label>
            <input type="file" name="file" required>
        </div>

        <button type="submit">بدء التحويل والتحميل</button>
    </form>

    <div class="footer">
        يعتمد على تقنية Aspose للذكاء الاصطناعي في تحليل النصوص العربية
    </div>
</div>

</body>
</html>