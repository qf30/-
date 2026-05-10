<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Delta RXZ Hub</title>
    <style>
        /* تصميم الواجهة - Minimalist White Design */
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f0f2f5;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .main-container {
            background-color: #ffffff;
            width: 400px;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            text-align: center;
            border: 1px solid #e0e0e0;
        }

        h1 {
            color: #1a1a1a;
            margin-bottom: 5px;
            font-size: 24px;
        }

        .tag {
            background: #007bff;
            color: white;
            padding: 2px 10px;
            border-radius: 20px;
            font-size: 12px;
            display: inline-block;
            margin-bottom: 20px;
        }

        .control-panel {
            text-align: right;
            margin-top: 20px;
        }

        .feature-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid #f0f0f0;
        }

        /* أزرار التحكم (Switch) */
        .switch {
            position: relative;
            display: inline-block;
            width: 45px;
            height: 24px;
        }

        .switch input { opacity: 0; width: 0; height: 0; }

        .slider {
            position: absolute;
            cursor: pointer;
            top: 0; left: 0; right: 0; bottom: 0;
            background-color: #ccc;
            transition: .4s;
            border-radius: 34px;
        }

        .slider:before {
            position: absolute;
            content: "";
            height: 18px; width: 18px;
            left: 3px; bottom: 3px;
            background-color: white;
            transition: .4s;
            border-radius: 50%;
        }

        input:checked + .slider { background-color: #28a745; }
        input:checked + .slider:before { transform: translateX(21px); }

        /* زر الديسكورد */
        .discord-btn {
            background-color: #5865F2;
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 8px;
            width: 100%;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            margin-top: 20px;
            transition: 0.3s;
            text-decoration: none;
            display: block;
        }

        .discord-btn:hover {
            background-color: #4752c4;
            transform: translateY(-2px);
        }

        .footer {
            margin-top: 15px;
            font-size: 11px;
            color: #888;
        }
    </style>
</head>
<body>

<div class="main-container">
    <h1>RXZ HUB</h1>
    <div class="tag">Delta Executor Compatible</div>

    <div class="control-panel">
        <div class="feature-item">
            <span>تفعيل الهاك الأساسي</span>
            <label class="switch">
                <input type="checkbox" id="mainHack">
                <span class="slider"></span>
            </label>
        </div>

        <div class="feature-item">
            <span>سرعة خارقة (Speed)</span>
            <label class="switch">
                <input type="checkbox" id="speedHack">
                <span class="slider"></span>
            </label>
        </div>

        <div class="feature-item">
            <span>رؤية خلف الجدران (ESP)</span>
            <label class="switch">
                <input type="checkbox" checked>
                <span class="slider"></span>
            </label>
        </div>
    </div>

    <!-- زر الديسكورد -->
    <a href="https://discord.gg/yourlink" target="_blank" class="discord-btn">
        الانضمام إلى ديسكورد RXZ
    </a>

    <div class="footer">
        تم التطوير بواسطة RXZ © 2026
    </div>
</div>

<script>
    // برمجة الأزرار
    document.getElementById('mainHack').addEventListener('change', function() {
        if(this.checked) {
            alert('تم تفعيل هاك RXZ بنجاح!');
        }
    });

    document.getElementById('speedHack').addEventListener('change', function() {
        console.log("Speed Hack Status: " + this.checked);
    });
</script>

</body>
</html>
