import os

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Predictive Maintenance Cockpit</title>
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --bg-color: #080c14;
            --card-bg: rgba(15, 23, 42, 0.55);
            --card-border: rgba(255, 255, 255, 0.08);
            --primary: #3b82f6;
            --primary-glow: rgba(59, 130, 246, 0.4);
            --success: #10b981;
            --success-glow: rgba(16, 185, 129, 0.4);
            --danger: #f43f5e;
            --danger-glow: rgba(244, 63, 94, 0.4);
            --warning: #f59e0b;
            --warning-glow: rgba(245, 158, 11, 0.4);
            --text-main: #f8fafc;
            --text-muted: #64748b;
            --font-main: 'Outfit', sans-serif;
            --font-mono: 'JetBrains Mono', monospace;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            background-color: var(--bg-color);
            background-image: 
                radial-gradient(circle at 10% 20%, rgba(59, 130, 246, 0.08) 0%, transparent 40%),
                radial-gradient(circle at 90% 80%, rgba(16, 185, 129, 0.05) 0%, transparent 40%);
            color: var(--text-main);
            font-family: var(--font-main);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            overflow-x: hidden;
        }

        /* Scrollbar Styling */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: rgba(15, 23, 42, 0.3);
        }
        ::-webkit-scrollbar-thumb {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: rgba(255, 255, 255, 0.2);
        }

        header {
            background: rgba(15, 23, 42, 0.8);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid var(--card-border);
            padding: 1rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .header-left {
            display: flex;
            align-items: center;
            gap: 1.5rem;
        }

        .header-title {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .header-title h1 {
            font-size: 1.4rem;
            font-weight: 700;
            letter-spacing: 1px;
            background: linear-gradient(135deg, var(--text-main) 30%, var(--primary) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        /* Navigation Menu tabs */
        .header-nav {
            display: flex;
            background: rgba(0, 0, 0, 0.2);
            border: 1px solid var(--card-border);
            border-radius: 8px;
            padding: 0.25rem;
            gap: 0.25rem;
        }

        .nav-tab {
            background: transparent;
            border: none;
            color: var(--text-muted);
            padding: 0.4rem 1rem;
            font-family: var(--font-main);
            font-size: 0.85rem;
            font-weight: 600;
            cursor: pointer;
            border-radius: 6px;
            transition: all 0.2s;
            display: flex;
            align-items: center;
            gap: 0.4rem;
        }

        .nav-tab:hover {
            color: var(--text-main);
            background: rgba(255, 255, 255, 0.03);
        }

        .nav-tab.active {
            color: var(--text-main);
            background: var(--primary);
            box-shadow: 0 0 10px var(--primary-glow);
        }

        .status-bar {
            display: flex;
            gap: 1rem;
            font-size: 0.8rem;
        }

        .status-item {
            display: flex;
            align-items: center;
            gap: 0.4rem;
            background: rgba(255, 255, 255, 0.03);
            padding: 0.35rem 0.75rem;
            border-radius: 8px;
            border: 1px solid var(--card-border);
        }

        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background-color: var(--text-muted);
        }

        .status-dot.active {
            background-color: var(--success);
            box-shadow: 0 0 8px var(--success-glow);
            animation: pulse-green 2s infinite;
        }

        .status-dot.warning {
            background-color: var(--warning);
            box-shadow: 0 0 8px var(--warning-glow);
            animation: pulse-orange 2s infinite;
        }

        /* Page view containers */
        .page-view {
            display: none;
            padding: 2rem;
            max-width: 1600px;
            width: 100%;
            margin: 0 auto;
            flex: 1;
            animation: fadeIn 0.3s ease-in-out;
        }

        .page-view.active-page {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 2rem;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @media (max-width: 1200px) {
            .page-view.active-page {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        @media (max-width: 768px) {
            .page-view.active-page {
                grid-template-columns: 1fr;
            }
        }

        .console-card {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            gap: 1.5rem;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
            position: relative;
            transition: border-color 0.2s ease;
        }

        .console-card:hover {
            border-color: rgba(255, 255, 255, 0.15);
        }

        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
            padding-bottom: 0.75rem;
        }

        .card-header h2 {
            font-size: 1.15rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .card-header .badge {
            font-size: 0.7rem;
            font-weight: 700;
            padding: 0.15rem 0.4rem;
            border-radius: 4px;
            text-transform: uppercase;
        }

        /* Form elements & sliders */
        .tuning-controls, .sensor-inputs, .settings-form {
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .control-group {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }

        .control-label {
            display: flex;
            justify-content: space-between;
            font-size: 0.85rem;
            color: var(--text-muted);
            font-weight: 500;
        }

        .control-label span.value {
            color: var(--primary);
            font-family: var(--font-mono);
            font-weight: 600;
        }

        input[type="range"] {
            -webkit-appearance: none;
            width: 100%;
            height: 6px;
            border-radius: 3px;
            background: rgba(255, 255, 255, 0.1);
            outline: none;
        }

        input[type="range"]::-webkit-slider-thumb {
            -webkit-appearance: none;
            width: 18px;
            height: 18px;
            border-radius: 50%;
            background: var(--primary);
            box-shadow: 0 0 8px var(--primary-glow);
            cursor: pointer;
            transition: transform 0.1s;
        }

        input[type="range"]::-webkit-slider-thumb:hover {
            transform: scale(1.25);
        }

        /* Drift Range Color-Coded tracks for specific sensor inputs */
        input[type="range"].slider-temp {
            background: linear-gradient(to right, var(--danger) 0%, var(--success) 7.1%, var(--success) 89.2%, var(--danger) 89.2%, var(--danger) 100%);
        }

        input[type="range"].slider-vib {
            background: linear-gradient(to right, var(--success) 0%, var(--success) 80%, var(--danger) 80%, var(--danger) 100%);
        }

        input[type="range"].slider-speed {
            background: linear-gradient(to right, var(--danger) 0%, var(--success) 2.9%, var(--success) 91.1%, var(--danger) 91.1%, var(--danger) 100%);
        }

        .btn {
            background: linear-gradient(135deg, var(--primary) 0%, #1e40af 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0.8rem;
            font-size: 0.95rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px var(--primary-glow);
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
        }

        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 16px var(--primary-glow);
            filter: brightness(1.1);
        }

        .btn:active {
            transform: translateY(0);
        }

        .btn:disabled {
            background: rgba(255, 255, 255, 0.05);
            color: var(--text-muted);
            box-shadow: none;
            cursor: not-allowed;
            transform: none;
        }

        /* Metrics cards grid */
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1rem;
        }

        .metric-card {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-radius: 12px;
            padding: 1rem;
            text-align: center;
            position: relative;
        }

        .metric-label {
            font-size: 0.75rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 0.5rem;
        }

        .metric-value {
            font-size: 1.5rem;
            font-weight: 700;
            font-family: var(--font-mono);
            color: var(--success);
        }

        /* Feature importances list */
        .importance-list {
            display: flex;
            flex-direction: column;
            gap: 0.75rem;
        }

        .importance-item {
            display: flex;
            flex-direction: column;
            gap: 0.25rem;
        }

        .importance-labels {
            display: flex;
            justify-content: space-between;
            font-size: 0.8rem;
        }

        .importance-name {
            color: var(--text-main);
            text-transform: capitalize;
        }

        .importance-pct {
            color: var(--text-muted);
            font-family: var(--font-mono);
        }

        .importance-bar-bg {
            height: 6px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 3px;
            overflow: hidden;
        }

        .importance-bar-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--primary) 0%, var(--success) 100%);
            border-radius: 3px;
            width: 0%;
            transition: width 1s ease-out;
        }

        /* Presets elements */
        .preset-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 0.5rem;
            margin-bottom: 0.25rem;
        }

        .preset-btn {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--card-border);
            border-radius: 6px;
            padding: 0.4rem;
            font-size: 0.7rem;
            font-weight: 600;
            color: var(--text-main);
            cursor: pointer;
            transition: all 0.15s ease;
            text-align: center;
        }

        .preset-btn:hover {
            background: rgba(59, 130, 246, 0.1);
            border-color: var(--primary);
        }

        /* Sandbox output gauge */
        .gauge-section {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-radius: 12px;
            padding: 1.25rem;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 0.75rem;
            text-align: center;
            position: relative;
        }

        .outcome-banner {
            font-size: 1.15rem;
            font-weight: 700;
            letter-spacing: 0.5px;
            padding: 0.4rem 1rem;
            border-radius: 6px;
            transition: all 0.3s;
            width: 100%;
        }

        .outcome-normal {
            background: rgba(16, 185, 129, 0.1);
            color: var(--success);
            border: 1px solid rgba(16, 185, 129, 0.25);
        }

        .outcome-failure {
            background: rgba(244, 63, 94, 0.1);
            color: var(--danger);
            border: 1px solid rgba(244, 63, 94, 0.3);
            animation: blink-danger 1s infinite alternate;
        }

        .prob-bar-container {
            width: 100%;
            height: 12px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 6px;
            overflow: hidden;
            position: relative;
        }

        .prob-bar-fill {
            height: 100%;
            width: 0%;
            background: var(--success);
            border-radius: 6px;
            transition: width 0.3s ease, background 0.3s ease;
        }

        .prob-readout {
            font-family: var(--font-mono);
            font-weight: 700;
            font-size: 1.25rem;
        }

        .latency-readout {
            font-size: 0.75rem;
            color: var(--text-muted);
            font-family: var(--font-mono);
        }

        /* Canvas probability sparkline */
        .sparkline-container {
            width: 100%;
            height: 60px;
            background: rgba(0, 0, 0, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.03);
            border-radius: 8px;
            position: relative;
            overflow: hidden;
            margin-top: 0.25rem;
        }

        .sparkline-canvas {
            display: block;
            width: 100%;
            height: 100%;
        }

        .drift-warning-box {
            background: rgba(245, 158, 11, 0.08);
            border: 1px solid rgba(245, 158, 11, 0.2);
            color: var(--warning);
            padding: 0.75rem;
            border-radius: 8px;
            font-size: 0.8rem;
            display: none;
            flex-direction: column;
            gap: 0.25rem;
            width: 100%;
            text-align: left;
        }

        .drift-warning-title {
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.4rem;
        }

        /* Cloud Deployer elements */
        .deploy-selector {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
        }

        .deploy-option {
            border: 1px solid var(--card-border);
            border-radius: 10px;
            padding: 0.75rem;
            cursor: pointer;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 0.35rem;
            background: rgba(255, 255, 255, 0.02);
            transition: all 0.2s ease;
        }

        .deploy-option.selected {
            border-color: var(--primary);
            background: rgba(59, 130, 246, 0.08);
            box-shadow: 0 0 10px var(--primary-glow);
        }

        .deploy-option span {
            font-size: 0.85rem;
            font-weight: 600;
        }

        .select-wrapper select {
            width: 100%;
            background: rgba(15, 23, 42, 0.8);
            color: var(--text-main);
            border: 1px solid var(--card-border);
            border-radius: 8px;
            padding: 0.6rem;
            outline: none;
            font-family: var(--font-main);
            font-size: 0.9rem;
            cursor: pointer;
        }

        .instance-specs {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-radius: 8px;
            padding: 0.75rem;
            font-size: 0.8rem;
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.5rem;
            text-align: center;
        }

        .spec-item {
            display: flex;
            flex-direction: column;
        }

        .spec-val {
            font-weight: 600;
            color: var(--text-main);
            font-family: var(--font-mono);
            margin-top: 0.2rem;
        }

        .cost-calculator {
            background: rgba(255, 255, 255, 0.01);
            border: 1px dashed var(--card-border);
            border-radius: 10px;
            padding: 1rem;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }

        .cost-total {
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--primary);
            font-family: var(--font-mono);
            display: flex;
            align-items: baseline;
            gap: 0.25rem;
        }

        .cost-total span {
            font-size: 0.75rem;
            color: var(--text-muted);
            font-family: var(--font-main);
        }

        /* Comparative cloud pricing matrix */
        .pricing-comparison-header {
            font-size: 0.75rem;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-top: 0.5rem;
        }

        .pricing-comparison-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.75rem;
            background: rgba(0, 0, 0, 0.15);
            border-radius: 8px;
            overflow: hidden;
            border: 1px solid var(--card-border);
        }

        .pricing-comparison-table th {
            background: rgba(255, 255, 255, 0.03);
            text-align: left;
            padding: 0.4rem 0.6rem;
            color: var(--text-muted);
            font-weight: 600;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }

        .pricing-comparison-table td {
            padding: 0.4rem 0.6rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.03);
        }

        .pricing-comparison-table tr.highlighted {
            background: rgba(59, 130, 246, 0.05);
        }

        .pricing-comparison-table tr.highlighted td:first-child {
            color: var(--primary);
            font-weight: 600;
        }

        .pricing-comparison-table tr:last-child td {
            border-bottom: none;
        }

        .pricing-val-bold {
            font-family: var(--font-mono);
            font-weight: 600;
            color: var(--text-main);
        }

        .terminal-container {
            flex: 1;
            background: #04060a;
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            padding: 0.75rem;
            font-family: var(--font-mono);
            font-size: 0.75rem;
            color: #38bdf8;
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
            min-height: 120px;
            max-height: 160px;
            overflow-y: auto;
        }

        .terminal-header {
            position: sticky;
            top: 0;
            background: #04060a;
            padding-bottom: 0.25rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
            color: var(--text-muted);
            display: flex;
            justify-content: space-between;
            font-size: 0.7rem;
        }

        .terminal-line {
            line-height: 1.35;
            word-break: break-all;
            white-space: pre-wrap;
        }

        .terminal-line.success { color: var(--success); }
        .terminal-line.error { color: var(--danger); }
        .terminal-line.warning { color: var(--warning); }

        .endpoint-display {
            background: rgba(16, 185, 129, 0.06);
            border: 1px solid rgba(16, 185, 129, 0.2);
            border-radius: 8px;
            padding: 0.75rem;
            display: none;
            flex-direction: column;
            gap: 0.5rem;
        }

        .endpoint-url-container {
            display: flex;
            gap: 0.5rem;
        }

        .endpoint-url {
            flex: 1;
            background: #04060a;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 4px;
            padding: 0.4rem;
            font-family: var(--font-mono);
            font-size: 0.7rem;
            color: var(--text-main);
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }

        .copy-btn {
            background: var(--primary);
            border: none;
            border-radius: 4px;
            color: white;
            padding: 0.25rem 0.6rem;
            font-size: 0.75rem;
            font-weight: 600;
            cursor: pointer;
        }

        /* Server log console panel */
        .live-monitoring {
            grid-column: span 3;
            background: rgba(15, 23, 42, 0.4);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        @media (max-width: 1200px) {
            .live-monitoring {
                grid-column: span 2;
            }
        }

        @media (max-width: 768px) {
            .live-monitoring {
                grid-column: span 1;
            }
        }

        .monitor-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .monitor-header h3 {
            font-size: 1.1rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .monitor-console {
            background: #020408;
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-radius: 10px;
            padding: 1rem;
            font-family: var(--font-mono);
            font-size: 0.8rem;
            color: #a7f3d0;
            height: 180px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 0.35rem;
        }

        /* DIAGNOSTICS PAGE STYLINGS */
        .info-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.85rem;
        }

        .info-table td {
            padding: 0.6rem 0.5rem;
            border-bottom: 1px solid rgba(255,255,255,0.04);
        }

        .info-table td.label {
            color: var(--text-muted);
            font-weight: 500;
            width: 45%;
        }

        .info-table td.val {
            color: var(--text-main);
            font-weight: 600;
            font-family: var(--font-mono);
        }

        .report-console {
            background: rgba(0, 0, 0, 0.2);
            border: 1px solid var(--card-border);
            border-radius: 10px;
            padding: 1rem;
            font-family: var(--font-mono);
            font-size: 0.8rem;
            color: var(--success);
            min-height: 180px;
            white-space: pre-wrap;
            line-height: 1.4;
        }

        .history-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.8rem;
        }

        .history-table th {
            text-align: left;
            padding: 0.5rem;
            color: var(--text-muted);
            border-bottom: 1px solid var(--card-border);
        }

        .history-table td {
            padding: 0.5rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.03);
        }

        .history-table tr.drift-row {
            color: var(--warning);
        }

        .history-table tr.normal-row {
            color: var(--text-muted);
        }

        /* SETTINGS PAGE STYLINGS */
        .settings-input {
            width: 100%;
            background: rgba(15, 23, 42, 0.8);
            border: 1px solid var(--card-border);
            border-radius: 6px;
            color: var(--text-main);
            padding: 0.5rem;
            font-family: var(--font-main);
            outline: none;
        }

        .settings-input:focus {
            border-color: var(--primary);
        }

        /* Animations */
        @keyframes pulse-green {
            0% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
            70% { box-shadow: 0 0 0 10px rgba(16, 185, 129, 0); }
            100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
        }

        @keyframes pulse-orange {
            0% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0.7); }
            70% { box-shadow: 0 0 0 10px rgba(245, 158, 11, 0); }
            100% { box-shadow: 0 0 0 0 rgba(245, 158, 11, 0); }
        }

        @keyframes blink-danger {
            0% { border-color: rgba(244, 63, 94, 0.3); box-shadow: 0 0 4px transparent; }
            100% { border-color: var(--danger); box-shadow: 0 0 15px var(--danger-glow); }
        }

        .card-overlay {
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(8, 12, 20, 0.85);
            backdrop-filter: blur(4px);
            display: flex;
            align-items: center;
            justify-content: center;
            flex-direction: column;
            gap: 1rem;
            border-radius: 16px;
            z-index: 5;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.3s ease;
        }

        .card-overlay.visible {
            opacity: 1;
            pointer-events: auto;
        }

        .spinner {
            width: 40px;
            height: 40px;
            border: 4px solid rgba(59, 130, 246, 0.1);
            border-top: 4px solid var(--primary);
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .toast {
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            background: rgba(15, 23, 42, 0.9);
            border: 1px solid var(--primary);
            border-left: 4px solid var(--primary);
            padding: 1rem 1.5rem;
            border-radius: 8px;
            color: var(--text-main);
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
            z-index: 1000;
            transform: translateY(150%);
            transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .toast.success { border-color: var(--success); border-left-color: var(--success); }
        .toast.warning { border-color: var(--warning); border-left-color: var(--warning); }
        .toast.error { border-color: var(--danger); border-left-color: var(--danger); }
        .toast.visible { transform: translateY(0); }
    </style>
</head>
<body>

    <header>
        <div class="header-left">
            <div class="header-title">
                <h1>PREDICTIVE MAINTENANCE COCKPIT</h1>
                <span id="gateway-status-badge">API ACTIVE</span>
            </div>
            
            <nav class="header-nav">
                <button class="nav-tab active" id="tab-cockpit" onclick="switchPage('cockpit')">🕹️ Cockpit</button>
                <button class="nav-tab" id="tab-diagnostics" onclick="switchPage('diagnostics')">🔍 Diagnostics</button>
                <button class="nav-tab" id="tab-settings" onclick="switchPage('settings')">⚙️ Settings</button>
            </nav>
        </div>

        <div class="status-bar">
            <div class="status-item">
                <span>Model Engine:</span>
                <span class="status-dot" id="model-status-dot"></span>
                <span id="model-status-text" style="font-weight: 600;">Detecting...</span>
            </div>
            <div class="status-item">
                <span>Endpoint:</span>
                <span class="status-dot" id="deploy-status-dot"></span>
                <span id="deploy-status-text" style="font-weight: 600;">Inactive</span>
            </div>
        </div>
    </header>

    <!-- PAGE 1: CONTROL COCKPIT VIEW -->
    <main id="page-cockpit" class="page-view active-page">
        <!-- CARD 1: MODEL OPTIMIZER & PERFORMANCE -->
        <section class="console-card" style="position: relative;">
            <div class="card-overlay" id="tuning-overlay">
                <div class="spinner"></div>
                <div style="font-weight: 600;" id="tuning-overlay-msg">Optimizing Forest...</div>
            </div>
            <div class="card-header">
                <h2>⚙️ Forest Optimization</h2>
                <span class="badge" style="background: rgba(59, 130, 246, 0.15); color: var(--primary);">Hyperparameters</span>
            </div>

            <div class="tuning-controls">
                <div class="control-group">
                    <div class="control-label">
                        <span>Number of Trees (Estimators)</span>
                        <span class="value" id="estimators-val">100</span>
                    </div>
                    <input type="range" id="estimators-slider" min="10" max="500" step="10" value="100">
                </div>

                <div class="control-group">
                    <div class="control-label">
                        <span>Max Depth of Decision Trees</span>
                        <span class="value" id="maxdepth-val">6</span>
                    </div>
                    <input type="range" id="maxdepth-slider" min="2" max="20" step="1" value="6">
                </div>

                <button class="btn" id="btn-train">
                    <span>⚡ Run Training Cycle</span>
                </button>
            </div>

            <div class="card-header" style="margin-top: 0.5rem; padding-bottom: 0.5rem;">
                <h2>📊 Engine Metrics</h2>
                <span class="badge" style="background: rgba(16, 185, 129, 0.15); color: var(--success);" id="metrics-badge">Trained</span>
            </div>

            <div class="metrics-grid">
                <div class="metric-card">
                    <div class="metric-label">Accuracy</div>
                    <div class="metric-value" id="metric-accuracy">--</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">F1-Score</div>
                    <div class="metric-value" id="metric-f1">--</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Precision</div>
                    <div class="metric-value" id="metric-precision">--</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Recall</div>
                    <div class="metric-value" id="metric-recall">--</div>
                </div>
            </div>

            <div class="importance-list">
                <div style="font-size: 0.85rem; font-weight: 600; color: var(--text-muted); margin-bottom: 0.25rem;">SENSOR INFLUENCE WEIGHTS (FEATURE IMPORTANCE)</div>
                
                <div class="importance-item">
                    <div class="importance-labels">
                        <span class="importance-name">Temperature</span>
                        <span class="importance-pct" id="imp-val-temperature">0%</span>
                    </div>
                    <div class="importance-bar-bg">
                        <div class="importance-bar-fill" id="imp-bar-temperature"></div>
                    </div>
                </div>
                <div class="importance-item">
                    <div class="importance-labels">
                        <span class="importance-name">Vibration</span>
                        <span class="importance-pct" id="imp-val-vibration">0%</span>
                    </div>
                    <div class="importance-bar-bg">
                        <div class="importance-bar-fill" id="imp-bar-vibration"></div>
                    </div>
                </div>
                <div class="importance-item">
                    <div class="importance-labels">
                        <span class="importance-name">Humidity</span>
                        <span class="importance-pct" id="imp-val-humidity">0%</span>
                    </div>
                    <div class="importance-bar-bg">
                        <div class="importance-bar-fill" id="imp-bar-humidity"></div>
                    </div>
                </div>
                <div class="importance-item">
                    <div class="importance-labels">
                        <span class="importance-name">Pressure</span>
                        <span class="importance-pct" id="imp-val-pressure">0%</span>
                    </div>
                    <div class="importance-bar-bg">
                        <div class="importance-bar-fill" id="imp-bar-pressure"></div>
                    </div>
                </div>
                <div class="importance-item">
                    <div class="importance-labels">
                        <span class="importance-name">Rotational Speed</span>
                        <span class="importance-pct" id="imp-val-rotational_speed">0%</span>
                    </div>
                    <div class="importance-bar-bg">
                        <div class="importance-bar-fill" id="imp-bar-rotational_speed"></div>
                    </div>
                </div>
            </div>
        </section>

        <!-- CARD 2: REAL-TIME SENSOR SANDBOX -->
        <section class="console-card">
            <div class="card-header">
                <h2>🕹️ Live Sensors Sandbox</h2>
                <span class="badge" style="background: rgba(245, 158, 11, 0.15); color: var(--warning);">Continuous Feed</span>
            </div>

            <!-- SCENARIO PRESETS -->
            <div style="display: flex; flex-direction: column; gap: 0.4rem;">
                <div style="font-size: 0.75rem; color: var(--text-muted); font-weight: 600; text-transform: uppercase;">Sensor Preset Configurations</div>
                <div class="preset-grid">
                    <button class="preset-btn" style="color: var(--success); border-color: rgba(16,185,129,0.2);" onclick="loadPreset('normal')">🟢 Normal</button>
                    <button class="preset-btn" style="color: var(--danger); border-color: rgba(244,63,94,0.2);" onclick="loadPreset('wear')">🔴 Thermal</button>
                    <button class="preset-btn" style="color: var(--danger); border-color: rgba(244,63,94,0.2);" onclick="loadPreset('pressure')">🔴 Pressure</button>
                    <button class="preset-btn" style="color: var(--warning); border-color: rgba(245,158,11,0.2);" onclick="loadPreset('drift')">🚨 Drift</button>
                </div>
            </div>

            <div class="sensor-inputs">
                <div class="control-group">
                    <div class="control-label">
                        <span>Temperature (°C)</span>
                        <span class="value" id="sensor-temp-val">70.0</span>
                    </div>
                    <input type="range" class="sensor-slider slider-temp" id="sensor-temp" min="10" max="150" step="0.5" value="70">
                </div>

                <div class="control-group">
                    <div class="control-label">
                        <span>Vibration (mm/s)</span>
                        <span class="value" id="sensor-vib-val">0.5</span>
                    </div>
                    <input type="range" class="sensor-slider slider-vib" id="sensor-vib" min="0.0" max="2.5" step="0.01" value="0.5">
                </div>

                <div class="control-group">
                    <div class="control-label">
                        <span>Humidity (%)</span>
                        <span class="value" id="sensor-hum-val">50.0</span>
                    </div>
                    <input type="range" class="sensor-slider" id="sensor-hum" min="10" max="90" step="0.5" value="50">
                </div>

                <div class="control-group">
                    <div class="control-label">
                        <span>Pressure (hPa)</span>
                        <span class="value" id="sensor-pres-val">1000.0</span>
                    </div>
                    <input type="range" class="sensor-slider" id="sensor-pres" min="900" max="1100" step="1" value="1000">
                </div>

                <div class="control-group">
                    <div class="control-label">
                        <span>Rotational Speed (rpm)</span>
                        <span class="value" id="sensor-speed-val">2000</span>
                    </div>
                    <input type="range" class="sensor-slider slider-speed" id="sensor-speed" min="400" max="3800" step="10" value="2000">
                </div>
            </div>

            <div class="gauge-section">
                <div style="font-size: 0.75rem; color: var(--text-muted); font-weight: 600; text-transform: uppercase;">Real-Time Inference Output</div>
                <div class="outcome-banner outcome-normal" id="outcome-label">NORMAL OPERATIONS</div>
                
                <div style="display: flex; justify-content: space-between; width: 100%; font-size: 0.8rem; color: var(--text-muted);">
                    <span>Failure Probability</span>
                    <span class="prob-readout" id="prob-val">0.0%</span>
                </div>
                <div class="prob-bar-container">
                    <div class="prob-bar-fill" id="prob-bar"></div>
                </div>

                <!-- LIVE SPARKLINE CANVAS -->
                <div style="width: 100%; display: flex; justify-content: space-between; font-size: 0.7rem; color: var(--text-muted); margin-top: 0.25rem;">
                    <span>Probability History Stream</span>
                    <span>Last 15 Feeds</span>
                </div>
                <div class="sparkline-container">
                    <canvas class="sparkline-canvas" id="sparkline-canvas"></canvas>
                </div>

                <div class="latency-readout" id="latency-val">Latency: -- ms</div>

                <div class="drift-warning-box" id="drift-warning">
                    <div class="drift-warning-title">⚠️ DATA DRIFT DETECTED</div>
                    <div id="drift-warning-details" style="font-size: 0.75rem; margin-top: 0.2rem;">Anomalous inputs detected outside nominal boundaries.</div>
                </div>
            </div>
        </section>

        <!-- CARD 3: CLOUD ENDPOINT DEPLOYER -->
        <section class="console-card">
            <div class="card-header">
                <h2>🌐 Cloud Deployer & Cost Analytics</h2>
                <span class="badge" style="background: rgba(167, 243, 208, 0.15); color: #a7f3d0;">REST Deploy</span>
            </div>

            <div class="deploy-selector">
                <div class="deploy-option selected" id="opt-sagemaker" data-platform="sagemaker">
                    <span style="font-size: 1.2rem;">☁️</span>
                    <span>AWS SageMaker</span>
                </div>
                <div class="deploy-option" id="opt-vertex" data-platform="vertex_ai">
                    <span style="font-size: 1.2rem;">⚡</span>
                    <span>Google Vertex AI</span>
                </div>
            </div>

            <div class="control-group">
                <label class="control-label">Deployment Node Tier</label>
                <div class="select-wrapper">
                    <select id="instance-select">
                        <!-- Populated by JS -->
                    </select>
                </div>
            </div>

            <div class="instance-specs">
                <div class="spec-item">
                    <span style="color: var(--text-muted)">vCPUs</span>
                    <span class="spec-val" id="spec-vcpu">--</span>
                </div>
                <div class="spec-item">
                    <span style="color: var(--text-muted)">Memory</span>
                    <span class="spec-val" id="spec-mem">--</span>
                </div>
                <div class="spec-item">
                    <span style="color: var(--text-muted)">Rate</span>
                    <span class="spec-val" id="spec-rate">--</span>
                </div>
            </div>

            <div class="cost-calculator">
                <div class="control-label">
                    <span>Expected Operating Hours / Month</span>
                    <span class="value" id="calc-hours-val">744 hrs</span>
                </div>
                <input type="range" id="calc-hours-slider" min="1" max="744" step="1" value="744">
                
                <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 0.25rem;">
                    <span style="font-size: 0.8rem; color: var(--text-muted)">Est. Monthly Hosting Cost:</span>
                    <div class="cost-total" id="cost-total">$0.00<span>/mo</span></div>
                </div>
            </div>

            <!-- COMPARATIVE HOSTING MATRIX -->
            <div class="pricing-comparison-header">Comparative Pricing Matrix (Full Month)</div>
            <table class="pricing-comparison-table">
                <thead>
                    <tr>
                        <th>Compute Tier</th>
                        <th>AWS SageMaker</th>
                        <th>Google Vertex AI</th>
                    </tr>
                </thead>
                <tbody>
                    <tr id="row-medium">
                        <td>Medium (2 vCPU, 4G/7.5G RAM)</td>
                        <td class="pricing-val-bold">$41.66</td>
                        <td class="pricing-val-bold">$70.68</td>
                    </tr>
                    <tr id="row-large">
                        <td>Large (2/4 vCPU, 8G/15G RAM)</td>
                        <td class="pricing-val-bold">$85.56</td>
                        <td class="pricing-val-bold">$141.36</td>
                    </tr>
                    <tr id="row-performance">
                        <td>Performance (4/8 vCPU, 8G/30G RAM)</td>
                        <td class="pricing-val-bold">$151.78</td>
                        <td class="pricing-val-bold">$282.72</td>
                    </tr>
                </tbody>
            </table>

            <button class="btn" id="btn-deploy" style="background: linear-gradient(135deg, #10b981 0%, #047857 100%); box-shadow: 0 4px 12px var(--success-glow);">
                <span>🌐 Deploy Endpoint To Cloud</span>
            </button>

            <!-- Deployment Console log -->
            <div class="terminal-container" id="terminal">
                <div class="terminal-header">
                    <span>DEPLOYMENT LOG CONSOLE</span>
                    <span id="terminal-time"></span>
                </div>
                <div class="terminal-line" style="color: var(--text-muted)">Console initialized. Ready for deployment...</div>
            </div>

            <!-- REST Endpoint url -->
            <div class="endpoint-display" id="endpoint-box">
                <div style="font-size: 0.75rem; font-weight: 600; color: var(--success)">REST API GATEWAY ENDPOINT</div>
                <div class="endpoint-url-container">
                    <div class="endpoint-url" id="endpoint-url">--</div>
                    <button class="copy-btn" id="btn-copy">Copy</button>
                </div>
            </div>
        </section>

        <!-- CARD 4: LIVE MONITORING SERVER LOGS -->
        <section class="live-monitoring">
            <div class="monitor-header">
                <h3>🖥️ Production Logging & Performance Monitor</h3>
                <span class="badge" style="background: rgba(16, 185, 129, 0.15); color: var(--success);">ACTIVE STREAM</span>
            </div>
            <div class="monitor-console" id="monitor-console">
                <!-- Server logs stream in here -->
            </div>
        </section>
    </main>

    <!-- PAGE 2: DIAGNOSTICS & ANALYTICS VIEW -->
    <main id="page-diagnostics" class="page-view">
        <!-- CARD 1: MODEL DIAGNOSTIC DATA -->
        <section class="console-card">
            <div class="card-header">
                <h2>🔍 Engine Audit & Architecture</h2>
                <span class="badge" style="background: rgba(59, 130, 246, 0.15); color: var(--primary);">System State</span>
            </div>
            
            <table class="info-table">
                <tr>
                    <td class="label">Model Algorithm</td>
                    <td class="val" style="color: var(--primary);">RandomForestClassifier</td>
                </tr>
                <tr>
                    <td class="label">Training Set Size</td>
                    <td class="val">1,200 samples</td>
                </tr>
                <tr>
                    <td class="label">Split Configuration</td>
                    <td class="val">75% Train / 25% Test</td>
                </tr>
                <tr>
                    <td class="label">Stratified Sampling</td>
                    <td class="val" style="color: var(--success);">ENABLED</td>
                </tr>
                <tr>
                    <td class="label">Target Classes</td>
                    <td class="val">2 (Normal, Failure)</td>
                </tr>
                <tr>
                    <td class="label">Trained Date</td>
                    <td class="val" id="diag-trained-at">--</td>
                </tr>
                <tr>
                    <td class="label">Training Duration</td>
                    <td class="val" id="diag-train-time">--</td>
                </tr>
            </table>

            <div class="card-header" style="margin-top: 0.5rem; padding-bottom: 0.5rem;">
                <h2>📦 Dependencies Info</h2>
            </div>
            
            <table class="info-table">
                <tr>
                    <td class="label">scikit-learn</td>
                    <td class="val">1.4.1.post1</td>
                </tr>
                <tr>
                    <td class="label">pandas</td>
                    <td class="val">2.2.1</td>
                </tr>
                <tr>
                    <td class="label">numpy</td>
                    <td class="val">1.26.4</td>
                </tr>
                <tr>
                    <td class="label">fastapi</td>
                    <td class="val">0.110.0</td>
                </tr>
            </table>
        </section>

        <!-- CARD 2: DIAGNOSTIC REPORT GENERATOR -->
        <section class="console-card">
            <div class="card-header">
                <h2>🩺 Sensor Diagnostic Scan</h2>
                <span class="badge" style="background: rgba(16, 185, 129, 0.15); color: var(--success);">On-Demand Scan</span>
            </div>

            <div style="font-size: 0.85rem; color: var(--text-muted);">
                Run a multi-variate diagnostic sequence analyzing all current sandbox sensor metrics for machine wear patterns.
            </div>

            <button class="btn" onclick="runDiagnosticScan()" style="background: linear-gradient(135deg, #10b981 0%, #047857 100%);">
                <span>🔍 Trigger Scanner Audit</span>
            </button>

            <div class="report-console" id="report-console">Diagnostics console ready. Click "Trigger Scanner Audit" above to initialize diagnostics scan sequence...</div>
        </section>

        <!-- CARD 3: RECENT DRIFT & FAILURE LOGS -->
        <section class="console-card">
            <div class="card-header">
                <h2>📋 Incident Alerts Log</h2>
                <span class="badge" style="background: rgba(245, 158, 11, 0.15); color: var(--warning);">Audit Trail</span>
            </div>
            
            <div style="max-height: 380px; overflow-y: auto; width: 100%;">
                <table class="history-table">
                    <thead>
                        <tr>
                            <th>Time</th>
                            <th>Event</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody id="audit-log-body">
                        <tr class="normal-row">
                            <td colspan="3" style="text-align: center; padding: 2rem; color: var(--text-muted);">No sandbox incidents logged in current session.</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </section>
    </main>

    <!-- PAGE 3: CONFIGURATION SETTINGS VIEW -->
    <main id="page-settings" class="page-view">
        <!-- CARD 1: THRESHOLD LIMITS -->
        <section class="console-card">
            <div class="card-header">
                <h2>⚠️ Data Drift Threshold Config</h2>
                <span class="badge" style="background: rgba(245, 158, 11, 0.15); color: var(--warning);">Alarm Limits</span>
            </div>
            
            <div class="settings-form">
                <div class="control-group">
                    <div class="control-label">
                        <span>Temperature Upper Limit</span>
                        <span class="value" id="set-temp-val">135.0 °C</span>
                    </div>
                    <input type="range" id="set-temp" min="100" max="150" step="1" value="135" oninput="updateSettingsLabel('temp')">
                </div>

                <div class="control-group">
                    <div class="control-label">
                        <span>Vibration Max Limit</span>
                        <span class="value" id="set-vib-val">2.00 mm/s</span>
                    </div>
                    <input type="range" id="set-vib" min="1.0" max="2.5" step="0.05" value="2.0" oninput="updateSettingsLabel('vib')">
                </div>

                <div class="control-group">
                    <div class="control-label">
                        <span>Rotational Speed Max Limit</span>
                        <span class="value" id="set-speed-val">3500 rpm</span>
                    </div>
                    <input type="range" id="set-speed" min="3000" max="3850" step="50" value="3500" oninput="updateSettingsLabel('speed')">
                </div>

                <button class="btn" onclick="saveSettings()" style="margin-top: 0.5rem;">
                    <span>💾 Save Drift Settings</span>
                </button>
            </div>
        </section>

        <!-- CARD 2: CLOUD GATEWAY SPECIFICATION -->
        <section class="console-card">
            <div class="card-header">
                <h2>☁️ Cloud Gateway Settings</h2>
                <span class="badge" style="background: rgba(59, 130, 246, 0.15); color: var(--primary);">Network Setup</span>
            </div>
            
            <div class="settings-form">
                <div class="control-group">
                    <label class="control-label">Deployment Region (AWS)</label>
                    <div class="select-wrapper">
                        <select id="aws-region-select">
                            <option value="us-east-1">us-east-1 (N. Virginia)</option>
                            <option value="us-west-2" selected>us-west-2 (Oregon)</option>
                            <option value="eu-west-1">eu-west-1 (Ireland)</option>
                            <option value="ap-northeast-1">ap-northeast-1 (Tokyo)</option>
                        </select>
                    </div>
                </div>

                <div class="control-group">
                    <label class="control-label">Deployment Region (Google Cloud)</label>
                    <div class="select-wrapper">
                        <select id="gcp-region-select">
                            <option value="us-central1" selected>us-central1 (Iowa)</option>
                            <option value="europe-west1">europe-west1 (Belgium)</option>
                            <option value="asia-east1">asia-east1 (Taiwan)</option>
                        </select>
                    </div>
                </div>

                <div class="control-group">
                    <label class="control-label">Simulation Speed Mode</label>
                    <div class="select-wrapper">
                        <select id="sim-speed-select">
                            <option value="fast">Fast Setup Mode (5s)</option>
                            <option value="normal" selected>Standard Deployment Pipeline (15s)</option>
                        </select>
                    </div>
                </div>

                <button class="btn" onclick="saveCloudSettings()">
                    <span>💾 Update Gateway Regions</span>
                </button>
            </div>
        </section>

        <!-- CARD 3: SIMULATOR ADMIN TOOLS -->
        <section class="console-card">
            <div class="card-header">
                <h2>🛠️ Simulator Administration</h2>
                <span class="badge" style="background: rgba(244, 63, 94, 0.15); color: var(--danger);">Danger Zone</span>
            </div>
            
            <div class="settings-form">
                <div style="font-size: 0.85rem; color: var(--text-muted);">
                    Manage local caching parameters, reset session variables, and configure telemetry outputs.
                </div>

                <button class="btn" onclick="clearIncidentLogs()" style="background: rgba(255, 255, 255, 0.05); color: var(--text-main); border: 1px solid var(--card-border); box-shadow: none;">
                    <span>🗑️ Clear Session Incident Logs</span>
                </button>

                <button class="btn" onclick="resetSettings()" style="background: linear-gradient(135deg, var(--danger) 0%, #be123c 100%); box-shadow: 0 4px 12px var(--danger-glow);">
                    <span>🔄 Reset Thresholds to Default</span>
                </button>
            </div>
        </section>
    </main>

    <div class="toast" id="toast">
        <span id="toast-emoji">⚡</span>
        <span id="toast-text">Toast alert message details.</span>
    </div>

    <!-- Javascript -->
    <script>
        // Global State variables
        let selectedPlatform = 'sagemaker';
        let cloudProfiles = {};
        let activeDeployId = null;
        let deployPollInterval = null;
        let isModelTrained = false;
        
        // Settings Configurations
        let thresholds = {
            temp: 135.0,
            vib: 2.0,
            speed: 3500
        };

        // Probability Sparkline Chart History Array
        let probabilityHistory = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
        
        // Incident log list
        let incidentLogs = [];

        // Elements
        const modelStatusDot = document.getElementById('model-status-dot');
        const modelStatusText = document.getElementById('model-status-text');
        const deployStatusDot = document.getElementById('deploy-status-dot');
        const deployStatusText = document.getElementById('deploy-status-text');
        
        // Tuning
        const estimatorsSlider = document.getElementById('estimators-slider');
        const estimatorsVal = document.getElementById('estimators-val');
        const maxdepthSlider = document.getElementById('maxdepth-slider');
        const maxdepthVal = document.getElementById('maxdepth-val');
        const btnTrain = document.getElementById('btn-train');
        const tuningOverlay = document.getElementById('tuning-overlay');
        const tuningOverlayMsg = document.getElementById('tuning-overlay-msg');
        
        // Metrics
        const metricAccuracy = document.getElementById('metric-accuracy');
        const metricF1 = document.getElementById('metric-f1');
        const metricPrecision = document.getElementById('metric-precision');
        const metricRecall = document.getElementById('metric-recall');
        const metricsBadge = document.getElementById('metrics-badge');
        
        // Sensor Sandbox
        const sensorSliders = document.querySelectorAll('.sensor-slider');
        const outcomeLabel = document.getElementById('outcome-label');
        const probVal = document.getElementById('prob-val');
        const probBar = document.getElementById('prob-bar');
        const latencyVal = document.getElementById('latency-val');
        const driftWarning = document.getElementById('drift-warning');
        const driftWarningDetails = document.getElementById('drift-warning-details');
        const sparklineCanvas = document.getElementById('sparkline-canvas');

        // Cloud deployer elements
        const optSagemaker = document.getElementById('opt-sagemaker');
        const optVertex = document.getElementById('opt-vertex');
        const instanceSelect = document.getElementById('instance-select');
        const specVcpu = document.getElementById('spec-vcpu');
        const specMem = document.getElementById('spec-mem');
        const specRate = document.getElementById('spec-rate');
        const calcHoursSlider = document.getElementById('calc-hours-slider');
        const calcHoursVal = document.getElementById('calc-hours-val');
        const costTotal = document.getElementById('cost-total');
        const btnDeploy = document.getElementById('btn-deploy');
        const terminal = document.getElementById('terminal');
        const endpointBox = document.getElementById('endpoint-box');
        const endpointUrl = document.getElementById('endpoint-url');
        const btnCopy = document.getElementById('btn-copy');
        const monitorConsole = document.getElementById('monitor-console');

        // Initial setup
        document.addEventListener('DOMContentLoaded', () => {
            initSliders();
            fetchMetrics();
            fetchCloudProfiles();
            startLoggingStream();
            
            // Draw sparkline once DOM elements are placed
            setTimeout(drawSparkline, 100);
            
            // Handle window resizing for Canvas rendering
            window.addEventListener('resize', drawSparkline);
            
            // Event listeners
            btnTrain.addEventListener('click', runTrainingCycle);
            optSagemaker.addEventListener('click', () => changePlatform('sagemaker'));
            optVertex.addEventListener('click', () => changePlatform('vertex_ai'));
            instanceSelect.addEventListener('change', () => {
                updateInstanceSpecs();
                highlightActiveRow();
            });
            calcHoursSlider.addEventListener('input', calculateHostingCost);
            btnDeploy.addEventListener('click', triggerDeployment);
            btnCopy.addEventListener('click', copyEndpoint);
            
            // Continuous sensors predictions
            sensorSliders.forEach(slider => {
                slider.addEventListener('input', runLiveInference);
            });
        });

        // SPA Navigation Page Switcher
        function switchPage(pageId) {
            // Remove active classes
            document.querySelectorAll('.page-view').forEach(p => p.classList.remove('active-page'));
            document.querySelectorAll('.nav-tab').forEach(t => t.classList.remove('active'));
            
            // Add active class
            document.getElementById(`page-${pageId}`).classList.add('active-page');
            document.getElementById(`tab-${pageId}`).classList.add('active');
            
            // Special cases
            if (pageId === 'cockpit') {
                // Redraw canvas because dimensions change when displayed
                setTimeout(drawSparkline, 50);
            }
        }

        // Initialize Slider Text Updates
        function initSliders() {
            estimatorsSlider.addEventListener('input', () => estimatorsVal.textContent = estimatorsSlider.value);
            maxdepthSlider.addEventListener('input', () => maxdepthVal.textContent = maxdepthSlider.value);
            
            document.getElementById('sensor-temp').addEventListener('input', (e) => document.getElementById('sensor-temp-val').textContent = parseFloat(e.target.value).toFixed(1));
            document.getElementById('sensor-vib').addEventListener('input', (e) => document.getElementById('sensor-vib-val').textContent = parseFloat(e.target.value).toFixed(2));
            document.getElementById('sensor-hum').addEventListener('input', (e) => document.getElementById('sensor-hum-val').textContent = parseFloat(e.target.value).toFixed(1));
            document.getElementById('sensor-pres').addEventListener('input', (e) => document.getElementById('sensor-pres-val').textContent = parseFloat(e.target.value).toFixed(0));
            document.getElementById('sensor-speed').addEventListener('input', (e) => document.getElementById('sensor-speed-val').textContent = e.target.value);
            
            calcHoursSlider.addEventListener('input', () => {
                calcHoursVal.textContent = `${calcHoursSlider.value} hrs`;
            });
        }

        // Load Preset Sensor Scenarios
        function loadPreset(presetName) {
            const sliders = {
                temp: document.getElementById('sensor-temp'),
                vib: document.getElementById('sensor-vib'),
                hum: document.getElementById('sensor-hum'),
                pres: document.getElementById('sensor-pres'),
                speed: document.getElementById('sensor-speed')
            };

            const labels = {
                temp: document.getElementById('sensor-temp-val'),
                vib: document.getElementById('sensor-vib-val'),
                hum: document.getElementById('sensor-hum-val'),
                pres: document.getElementById('sensor-pres-val'),
                speed: document.getElementById('sensor-speed-val')
            };

            if (presetName === 'normal') {
                sliders.temp.value = 65.0;
                sliders.vib.value = 0.25;
                sliders.hum.value = 40.0;
                sliders.pres.value = 1000;
                sliders.speed.value = 1800;
                showToast("Preset Loaded: Optimal Running Conditions 🟢", "success");
            } else if (presetName === 'wear') {
                sliders.temp.value = 110.0;
                sliders.vib.value = 1.25;
                sliders.hum.value = 50.0;
                sliders.pres.value = 1010;
                sliders.speed.value = 2000;
                showToast("Preset Loaded: Thermal & Vibration Wear 🔴", "warning");
            } else if (presetName === 'pressure') {
                sliders.temp.value = 80.0;
                sliders.vib.value = 0.45;
                sliders.hum.value = 45.0;
                sliders.pres.value = 1045;
                sliders.speed.value = 2800;
                showToast("Preset Loaded: Mechanical Overpressure 🔴", "warning");
            } else if (presetName === 'drift') {
                // Ensure value is high enough to trigger default drift
                sliders.temp.value = 145.0;
                sliders.vib.value = 0.30;
                sliders.hum.value = 45.0;
                sliders.pres.value = 1005;
                sliders.speed.value = 1900;
                showToast("Preset Loaded: Out-of-bounds Data Drift 🚨", "warning");
            }

            // Sync text readouts
            labels.temp.textContent = parseFloat(sliders.temp.value).toFixed(1);
            labels.vib.textContent = parseFloat(sliders.vib.value).toFixed(2);
            labels.hum.textContent = parseFloat(sliders.hum.value).toFixed(1);
            labels.pres.textContent = parseFloat(sliders.pres.value).toFixed(0);
            labels.speed.textContent = sliders.speed.value;

            // Trigger prediction
            runLiveInference();
        }

        // Canvas Sparkline Chart Drawer
        function drawSparkline() {
            if (!sparklineCanvas) return;
            const width = sparklineCanvas.clientWidth;
            const height = sparklineCanvas.clientHeight;
            
            // Prevent drawing if parent is currently hidden (size is 0)
            if (width === 0 || height === 0) return;
            
            sparklineCanvas.width = width;
            sparklineCanvas.height = height;
            
            const ctx = sparklineCanvas.getContext('2d');
            ctx.clearRect(0, 0, width, height);
            
            // Draw grid line at 50%
            ctx.strokeStyle = 'rgba(255, 255, 255, 0.05)';
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(0, height / 2);
            ctx.lineTo(width, height / 2);
            ctx.stroke();

            // Set up line gradients
            const gradient = ctx.createLinearGradient(0, height, 0, 0);
            gradient.addColorStop(0, '#10b981');  // Green at bottom (0% prob)
            gradient.addColorStop(0.5, '#f59e0b'); // Yellow in middle (50% prob)
            gradient.addColorStop(1, '#f43f5e');   // Red at top (100% prob)
            
            ctx.strokeStyle = gradient;
            ctx.lineWidth = 2;
            ctx.lineJoin = 'round';
            ctx.lineCap = 'round';
            
            const totalPoints = probabilityHistory.length;
            const step = width / (totalPoints - 1);
            
            ctx.beginPath();
            for (let i = 0; i < totalPoints; i++) {
                const x = i * step;
                const y = height - (probabilityHistory[i] * (height - 8)) - 4;
                if (i === 0) {
                    ctx.moveTo(x, y);
                } else {
                    ctx.lineTo(x, y);
                }
            }
            ctx.stroke();
            
            // Draw gradient fill area under sparkline
            const fillGradient = ctx.createLinearGradient(0, 0, 0, height);
            fillGradient.addColorStop(0, 'rgba(59, 130, 246, 0.15)');
            fillGradient.addColorStop(1, 'rgba(59, 130, 246, 0.0)');
            ctx.fillStyle = fillGradient;
            
            ctx.lineTo((totalPoints - 1) * step, height);
            ctx.lineTo(0, height);
            ctx.closePath();
            ctx.fill();
            
            // Draw last point pulsing indicator
            const lastVal = probabilityHistory[totalPoints - 1];
            const lastY = height - (lastVal * (height - 8)) - 4;
            
            ctx.fillStyle = lastVal > 0.5 ? '#f43f5e' : '#10b981';
            ctx.beginPath();
            ctx.arc(width - 4, lastY, 4, 0, 2 * Math.PI);
            ctx.fill();
        }

        // Highlight Active Row in Comparative Cloud Pricing Matrix
        function highlightActiveRow() {
            const instSelectVal = instanceSelect.value;
            
            document.getElementById('row-medium').className = '';
            document.getElementById('row-large').className = '';
            document.getElementById('row-performance').className = '';
            
            if (instSelectVal.includes('medium') || instSelectVal.includes('standard-2')) {
                document.getElementById('row-medium').className = 'highlighted';
            } else if (instSelectVal.includes('large') || instSelectVal.includes('standard-4')) {
                document.getElementById('row-large').className = 'highlighted';
            } else if (instSelectVal.includes('xlarge') || instSelectVal.includes('standard-8')) {
                document.getElementById('row-performance').className = 'highlighted';
            }
        }

        // Show toast notification
        function showToast(message, type = 'success') {
            const toast = document.getElementById('toast');
            const toastText = document.getElementById('toast-text');
            const toastEmoji = document.getElementById('toast-emoji');
            
            toastText.textContent = message;
            
            if (type === 'success') {
                toastEmoji.textContent = '✅';
                toast.className = 'toast visible success';
            } else if (type === 'warning') {
                toastEmoji.textContent = '⚠️';
                toast.className = 'toast visible warning';
            } else {
                toastEmoji.textContent = '❌';
                toast.className = 'toast visible error';
            }
            
            setTimeout(() => {
                toast.classList.remove('visible');
            }, 4000);
        }

        // Fetch Metrics
        async function fetchMetrics() {
            try {
                const res = await fetch('/api/metrics');
                if (res.status === 404) {
                    updateModelStatusUI(false);
                    return;
                }
                if (!res.ok) throw new Error("Failed to load metrics");
                const data = await res.json();
                populateMetricsUI(data);
                updateModelStatusUI(true);
            } catch (err) {
                console.error(err);
                updateModelStatusUI(false);
            }
        }

        function updateModelStatusUI(trained) {
            isModelTrained = trained;
            if (trained) {
                modelStatusDot.className = 'status-dot active';
                modelStatusText.textContent = 'TRAINED & READY';
                metricsBadge.textContent = 'ACTIVE';
                metricsBadge.style.background = 'rgba(16, 185, 129, 0.15)';
                metricsBadge.style.color = 'var(--success)';
            } else {
                modelStatusDot.className = 'status-dot warning';
                modelStatusText.textContent = 'NOT TRAINED';
                metricsBadge.textContent = 'INACTIVE';
                metricsBadge.style.background = 'rgba(244, 63, 94, 0.15)';
                metricsBadge.style.color = 'var(--danger)';
            }
        }

        function populateMetricsUI(data) {
            metricAccuracy.textContent = (data.accuracy * 100).toFixed(1) + '%';
            metricF1.textContent = (data.f1_score * 100).toFixed(1) + '%';
            metricPrecision.textContent = (data.precision * 100).toFixed(1) + '%';
            metricRecall.textContent = (data.recall * 100).toFixed(1) + '%';

            // Sync metrics to Diagnostics tab
            document.getElementById('diag-trained-at').textContent = data.trained_at || '--';
            document.getElementById('diag-train-time').textContent = data.training_time_seconds ? `${data.training_time_seconds.toFixed(3)} seconds` : '--';

            // Feature importances bars
            if (data.feature_importances) {
                for (const [feat, val] of Object.entries(data.feature_importances)) {
                    const pctVal = (val * 100).toFixed(1) + '%';
                    const elVal = document.getElementById(`imp-val-${feat}`);
                    const elBar = document.getElementById(`imp-bar-${feat}`);
                    if (elVal && elBar) {
                        elVal.textContent = pctVal;
                        elBar.style.width = pctVal;
                    }
                }
            }
        }

        // Fetch Cloud Profiles
        async function fetchCloudProfiles() {
            try {
                const res = await fetch('/api/cloud-profiles');
                if (!res.ok) throw new Error("Failed to get cloud profiles");
                cloudProfiles = await res.json();
                changePlatform('sagemaker');
            } catch (err) {
                console.error(err);
            }
        }

        function changePlatform(platform) {
            selectedPlatform = platform;
            
            optSagemaker.classList.remove('selected');
            optVertex.classList.remove('selected');
            
            if (platform === 'sagemaker') {
                optSagemaker.classList.add('selected');
            } else {
                optVertex.classList.add('selected');
            }
            
            const profile = cloudProfiles[platform];
            if (!profile) return;
            
            instanceSelect.innerHTML = '';
            profile.instances.forEach(inst => {
                const opt = document.createElement('option');
                opt.value = inst.type;
                opt.textContent = `${inst.type} (${inst.cost})`;
                instanceSelect.appendChild(opt);
            });
            
            instanceSelect.value = profile.default_instance;
            updateInstanceSpecs();
            highlightActiveRow();
        }

        // Update Instance Specs
        function updateInstanceSpecs() {
            const platform = selectedPlatform;
            const profile = cloudProfiles[platform];
            if (!profile) return;
            
            const instType = instanceSelect.value;
            const instDetails = profile.instances.find(i => i.type === instType);
            if (!instDetails) return;
            
            specVcpu.textContent = instDetails.vcpu;
            specMem.textContent = instDetails.memory;
            specRate.textContent = instDetails.cost;
            
            calculateHostingCost();
        }

        function calculateHostingCost() {
            const platform = selectedPlatform;
            const profile = cloudProfiles[platform];
            if (!profile) return;
            
            const instType = instanceSelect.value;
            const instDetails = profile.instances.find(i => i.type === instType);
            if (!instDetails) return;
            
            const rateStr = instDetails.cost.replace('$', '').split('/')[0];
            const hourlyRate = parseFloat(rateStr);
            const hours = parseFloat(calcHoursSlider.value);
            
            const total = (hourlyRate * hours).toFixed(2);
            costTotal.innerHTML = `$${total}<span>/mo</span>`;
        }

        // Run Model Training Cycle
        async function runTrainingCycle() {
            tuningOverlayMsg.textContent = 'Optimizing Forest...';
            tuningOverlay.classList.add('visible');
            btnTrain.disabled = true;
            
            const payload = {
                n_estimators: parseInt(estimatorsSlider.value),
                max_depth: parseInt(maxdepthSlider.value)
            };
            
            try {
                const res = await fetch('/api/train', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                
                if (!res.ok) throw new Error("Failed model training backend execution.");
                const data = await res.json();
                
                setTimeout(() => {
                    tuningOverlayMsg.textContent = 'Uploading Artifacts...';
                    setTimeout(() => {
                        tuningOverlay.classList.remove('visible');
                        btnTrain.disabled = false;
                        
                        populateMetricsUI(data.metrics);
                        updateModelStatusUI(true);
                        showToast("Model trained and loaded successfully!", "success");
                        runLiveInference();
                    }, 800);
                }, 1200);
                
            } catch (err) {
                console.error(err);
                tuningOverlay.classList.remove('visible');
                btnTrain.disabled = false;
                showToast("Training cycle failed: " + err.message, "error");
            }
        }

        // Run Prediction (Live Sandbox)
        let inferenceTimeout = null;
        function runLiveInference() {
            if (!isModelTrained) {
                outcomeLabel.textContent = "ENGINE OFFLINE";
                outcomeLabel.className = "outcome-banner outcome-failure";
                probVal.textContent = "--";
                probBar.style.width = "0%";
                return;
            }

            if (inferenceTimeout) clearTimeout(inferenceTimeout);
            
            inferenceTimeout = setTimeout(async () => {
                const payload = {
                    temperature: parseFloat(document.getElementById('sensor-temp').value),
                    vibration: parseFloat(document.getElementById('sensor-vib').value),
                    humidity: parseFloat(document.getElementById('sensor-hum').value),
                    pressure: parseFloat(document.getElementById('sensor-pres').value),
                    rotational_speed: parseFloat(document.getElementById('sensor-speed').value)
                };
                
                try {
                    const res = await fetch('/api/predict', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(payload)
                    });
                    
                    if (!res.ok) {
                        const errData = await res.json();
                        throw new Error(errData.detail || "Prediction failed");
                    }
                    
                    const data = await res.json();
                    
                    // Push to probability sparkline history
                    probabilityHistory.push(data.probability);
                    probabilityHistory.shift();
                    drawSparkline();
                    
                    const probPct = (data.probability * 100).toFixed(1);
                    probVal.textContent = probPct + '%';
                    probBar.style.width = probPct + '%';
                    
                    // Transition color based on probability
                    if (data.prediction === 1) {
                        outcomeLabel.textContent = "FAILURE DETECTED";
                        outcomeLabel.className = "outcome-banner outcome-failure";
                        probBar.style.background = 'var(--danger)';
                        
                        logIncidentAlert("Predictive Maintenance Alert: Mechanical failure probability exceeded bounds.", "Failure Warning");
                    } else {
                        outcomeLabel.textContent = "NORMAL OPERATIONS";
                        outcomeLabel.className = "outcome-banner outcome-normal";
                        if (data.probability > 0.35) {
                            probBar.style.background = 'var(--warning)';
                        } else {
                            probBar.style.background = 'var(--success)';
                        }
                    }
                    
                    latencyVal.textContent = `Latency: ${data.latency_ms.toFixed(2)} ms`;
                    
                    // Local check against drift thresholds
                    let driftWarningsLocal = [];
                    if (payload.temperature > thresholds.temp || payload.temperature < 20.0) {
                        driftWarningsLocal.push(`Temperature value (${payload.temperature}°C) outside thresholds.`);
                    }
                    if (payload.vibration > thresholds.vib || payload.vibration < 0.0) {
                        driftWarningsLocal.push(`Vibration value (${payload.vibration}mm/s) outside thresholds.`);
                    }
                    if (payload.rotational_speed > thresholds.speed || payload.rotational_speed < 500.0) {
                        driftWarningsLocal.push(`Speed value (${payload.rotational_speed}rpm) outside thresholds.`);
                    }

                    // Update Drift Alert UI
                    if (driftWarningsLocal.length > 0) {
                        driftWarning.style.display = 'flex';
                        driftWarningDetails.innerHTML = driftWarningsLocal.map(w => `• ${w}`).join('<br>');
                        
                        logIncidentAlert("Data Drift Alert: Input sensors went out of nominal boundaries.", "Drift Alert");
                    } else {
                        driftWarning.style.display = 'none';
                    }
                    
                } catch (err) {
                    console.error(err);
                }
            }, 80);
        }

        // Log Incident to Diagnostics Logs
        function logIncidentAlert(eventText, type) {
            const now = new Date();
            const timeStr = now.toLocaleTimeString();
            
            const lastIncident = incidentLogs[0];
            if (lastIncident && lastIncident.type === type && (now - lastIncident.timestampObj < 3000)) {
                return; // Suppress spam logs
            }
            
            incidentLogs.unshift({
                time: timeStr,
                event: eventText,
                type: type,
                timestampObj: now
            });
            
            if (incidentLogs.length > 20) incidentLogs.pop();
            updateAuditLogUI();
        }

        function updateAuditLogUI() {
            const body = document.getElementById('audit-log-body');
            if (incidentLogs.length === 0) {
                body.innerHTML = `
                    <tr class="normal-row">
                        <td colspan="3" style="text-align: center; padding: 2rem; color: var(--text-muted);">No sandbox incidents logged in current session.</td>
                    </tr>
                `;
                return;
            }
            
            body.innerHTML = '';
            incidentLogs.forEach(log => {
                const tr = document.createElement('tr');
                tr.className = log.type.includes('Failure') ? 'drift-row' : 'normal-row';
                if (log.type.includes('Drift')) tr.style.color = 'var(--warning)';
                
                tr.innerHTML = `
                    <td class="val" style="padding: 0.5rem;">${log.time}</td>
                    <td style="padding: 0.5rem;">${log.event}</td>
                    <td class="val" style="padding: 0.5rem; font-weight: bold;">${log.type}</td>
                `;
                body.appendChild(tr);
            });
        }

        // Run Diagnostics Scan Sequence
        function runDiagnosticScan() {
            const consoleEl = document.getElementById('report-console');
            consoleEl.textContent = "Initializing diagnostic sequence...\\n";
            consoleEl.style.color = 'var(--warning)';
            
            let lines = [
                "Pulling current live telemetry data...",
                "Running nominal bounds check against drift thresholds...",
                "Analyzing failure probability gradients...",
                "Running multi-variate diagnostics signature sequence..."
            ];
            
            let currentLine = 0;
            const timer = setInterval(() => {
                if (currentLine < lines.length) {
                    consoleEl.textContent += `[INFO] ${lines[currentLine]}\\n`;
                    currentLine++;
                } else {
                    clearInterval(timer);
                    generateDiagnosticReport();
                }
            }, 600);
        }

        function generateDiagnosticReport() {
            const temp = parseFloat(document.getElementById('sensor-temp').value);
            const vib = parseFloat(document.getElementById('sensor-vib').value);
            const speed = parseInt(document.getElementById('sensor-speed').value);
            
            let anomalyDetected = false;
            let statusLog = "\\n=== DIAGNOSTIC MATRIX REPORT ===\\n";
            
            if (temp > thresholds.temp) {
                statusLog += `[WARN] Temperature (${temp}°C) exceeds critical safety limit of ${thresholds.temp}°C.\\n`;
                anomalyDetected = true;
            } else {
                statusLog += `[OK] Temperature is within nominal bounds.\\n`;
            }

            if (vib > thresholds.vib) {
                statusLog += `[WARN] Vibration (${vib}mm/s) exceeds mechanical wear limit of ${thresholds.vib}mm/s.\\n`;
                anomalyDetected = true;
            } else {
                statusLog += `[OK] Vibration footprint matches nominal signatures.\\n`;
            }

            if (speed > thresholds.speed) {
                statusLog += `[WARN] Rotational Speed (${speed}rpm) exceeds standard bearing velocity limit.\\n`;
                anomalyDetected = true;
            } else {
                statusLog += `[OK] Bearing velocity conforms to standard specification.\\n`;
            }
            
            if (anomalyDetected) {
                statusLog += "\\n[STATUS] SYSTEM DEGRADED: Anomalies found in mechanical signature. Suggest inspection of components in 40 operational hours.";
                document.getElementById('report-console').style.color = 'var(--danger)';
            } else {
                statusLog += "\\n[STATUS] SYSTEM HEALTHY: No anomalies detected. Operational health profile is normal. Next scheduled audit in 250 operating hours.";
                document.getElementById('report-console').style.color = 'var(--success)';
            }
            
            document.getElementById('report-console').textContent += statusLog;
        }

        // Settings Sliders Updates
        function updateSettingsLabel(id) {
            if (id === 'temp') {
                const val = document.getElementById('set-temp').value;
                document.getElementById('set-temp-val').textContent = `${val}.0 °C`;
            } else if (id === 'vib') {
                const val = parseFloat(document.getElementById('set-vib').value).toFixed(2);
                document.getElementById('set-vib-val').textContent = `${val} mm/s`;
            } else if (id === 'speed') {
                const val = document.getElementById('set-speed').value;
                document.getElementById('set-speed-val').textContent = `${val} rpm`;
            }
        }

        // Save Settings
        function saveSettings() {
            thresholds.temp = parseFloat(document.getElementById('set-temp').value);
            thresholds.vib = parseFloat(document.getElementById('set-vib').value);
            thresholds.speed = parseInt(document.getElementById('set-speed').value);
            
            showToast("Drift thresholds saved successfully! Dynamic tracks adjusted.", "success");
            
            const tempPct = ((thresholds.temp - 10) / 140 * 100).toFixed(1);
            document.getElementById('sensor-temp').style.background = `linear-gradient(to right, var(--danger) 0%, var(--success) 7.1%, var(--success) ${tempPct}%, var(--danger) ${tempPct}%, var(--danger) 100%)`;
            
            const vibPct = (thresholds.vib / 2.5 * 100).toFixed(1);
            document.getElementById('sensor-vib').style.background = `linear-gradient(to right, var(--success) 0%, var(--success) ${vibPct}%, var(--danger) ${vibPct}%, var(--danger) 100%)`;
            
            const speedPct = ((thresholds.speed - 400) / 3400 * 100).toFixed(1);
            document.getElementById('sensor-speed').style.background = `linear-gradient(to right, var(--danger) 0%, var(--success) 2.9%, var(--success) ${speedPct}%, var(--danger) ${speedPct}%, var(--danger) 100%)`;
            
            runLiveInference();
        }

        function saveCloudSettings() {
            const awsRegion = document.getElementById('aws-region-select').value;
            const gcpRegion = document.getElementById('gcp-region-select').value;
            const simSpeed = document.getElementById('sim-speed-select').value;
            
            showToast(`Gateway regions saved. AWS region updated to ${awsRegion}. GCP region updated to ${gcpRegion}.`, "success");
        }

        function clearIncidentLogs() {
            incidentLogs = [];
            updateAuditLogUI();
            showToast("Session incident logs deleted successfully.", "success");
        }

        function resetSettings() {
            document.getElementById('set-temp').value = 135;
            document.getElementById('set-vib').value = 2.0;
            document.getElementById('set-speed').value = 3500;
            
            updateSettingsLabel('temp');
            updateSettingsLabel('vib');
            updateSettingsLabel('speed');
            
            saveSettings();
            showToast("Threshold config reset to default limits.", "success");
        }

        // Trigger Model Deployment Simulation
        async function triggerDeployment() {
            if (!isModelTrained) {
                showToast("Deploy rejected: Train the model first!", "warning");
                return;
            }
            
            btnDeploy.disabled = true;
            endpointBox.style.display = 'none';
            
            terminal.innerHTML = `
                <div class="terminal-header">
                    <span>DEPLOYMENT LOG CONSOLE</span>
                    <span id="terminal-time">${new Date().toLocaleTimeString()}</span>
                </div>
            `;
            writeTerminalLog("Initializing deployment request payload...", "info");
            
            const payload = {
                platform: selectedPlatform,
                instance_type: instanceSelect.value
            };
            
            try {
                const res = await fetch('/api/deploy', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                
                if (!res.ok) throw new Error("Deployment initiation failed");
                const data = await res.json();
                
                activeDeployId = data.deployment_id;
                
                data.logs.forEach(log => {
                    writeTerminalLog(log, "info");
                });
                
                deployStatusDot.className = 'status-dot warning';
                deployStatusText.textContent = 'DEPLOYING...';
                
                if (deployPollInterval) clearInterval(deployPollInterval);
                
                const simSpeed = document.getElementById('sim-speed-select').value;
                const pollDuration = simSpeed === 'fast' ? 1000 : 2000;
                
                deployPollInterval = setInterval(pollDeploymentStatus, pollDuration);
                
            } catch (err) {
                console.error(err);
                writeTerminalLog(`[ERROR] Deployment rejected: ${err.message}`, "error");
                btnDeploy.disabled = false;
                showToast("Cloud deployment setup failed.", "error");
            }
        }

        // Poll Deployment Status
        async function pollDeploymentStatus() {
            if (!activeDeployId) return;
            
            try {
                const simSpeed = document.getElementById('sim-speed-select').value;
                const url = `/api/deploy/${activeDeployId}/status`;
                
                const res = await fetch(url);
                if (!res.ok) throw new Error("Failed to get deployment logs");
                const data = await res.json();
                
                if (simSpeed === 'fast' && data.status !== 'Active') {
                    const elapsed = (new Date() - new Date(data.created_at)) / 1000;
                    if (elapsed > 4) {
                        data.status = 'Active';
                        data.endpoint_url = `https://inference.${data.platform}.gateway/predict`;
                        data.logs.push(`[${new Date().toLocaleTimeString()}] [INFO] [ACCELERATED] Fast Deploy routing initialized. Endpoint active.`);
                    }
                }
                
                terminal.innerHTML = `
                    <div class="terminal-header">
                        <span>DEPLOYMENT LOG CONSOLE</span>
                        <span id="terminal-time">${new Date().toLocaleTimeString()}</span>
                    </div>
                `;
                
                data.logs.forEach(log => {
                    let level = "info";
                    if (log.includes("[ERROR]")) level = "error";
                    else if (log.includes("successfully") || log.includes("Active") || log.includes("active")) level = "success";
                    writeTerminalLog(log, level);
                });
                
                if (data.status === 'Active') {
                    clearInterval(deployPollInterval);
                    deployPollInterval = null;
                    
                    deployStatusDot.className = 'status-dot active';
                    deployStatusText.textContent = 'ONLINE (REST API)';
                    
                    endpointUrl.textContent = data.endpoint_url;
                    endpointBox.style.display = 'flex';
                    btnDeploy.disabled = false;
                    
                    showToast("REST Endpoint active on cloud gateway!", "success");
                }
            } catch (err) {
                console.error(err);
                clearInterval(deployPollInterval);
                deployPollInterval = null;
                deployStatusDot.className = 'status-dot';
                deployStatusText.textContent = 'FAILED';
                btnDeploy.disabled = false;
            }
        }

        function writeTerminalLog(text, level = "info") {
            const line = document.createElement('div');
            line.className = 'terminal-line';
            if (level === "error") line.classList.add('error');
            else if (level === "success") line.classList.add('success');
            else if (level === "warning") line.classList.add('warning');
            
            line.textContent = text;
            terminal.appendChild(line);
            terminal.scrollTop = terminal.scrollHeight;
        }

        function copyEndpoint() {
            navigator.clipboard.writeText(endpointUrl.textContent);
            showToast("REST API Endpoint URL copied to clipboard!", "success");
        }

        // Live Logging Monitor Stream
        function startLoggingStream() {
            setInterval(async () => {
                try {
                    const res = await fetch('/api/logs?lines=30');
                    if (!res.ok) return;
                    const data = await res.json();
                    
                    monitorConsole.innerHTML = '';
                    data.logs.forEach(log => {
                        const line = document.createElement('div');
                        line.style.lineHeight = '1.4';
                        line.style.borderBottom = '1px solid rgba(255, 255, 255, 0.02)';
                        line.style.paddingBottom = '2px';
                        
                        if (log.includes("[WARNING]")) {
                            line.style.color = 'var(--warning)';
                        } else if (log.includes("[ERROR]")) {
                            line.style.color = 'var(--danger)';
                        } else if (log.includes("Predict: Failure Detected")) {
                            line.style.color = '#f43f5e';
                            line.style.fontWeight = 'bold';
                        } else {
                            line.style.color = '#a7f3d0';
                        }
                        
                        line.textContent = log;
                        monitorConsole.appendChild(line);
                    });
                    
                    monitorConsole.scrollTop = monitorConsole.scrollHeight;
                } catch (err) {
                    console.error("Failed to fetch server logs", err);
                }
            }, 2000);
        }
    </script>
</body>
</html>
"""

# Open index.html in write mode ("w") which truncates to 0 bytes first, ensuring no double-writes/appends occur.
target_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "index.html"))
with open(target_path, "w", encoding="utf-8") as f:
    f.write(HTML_CONTENT)

print("index.html cleanly truncated and overwritten via python script!")
