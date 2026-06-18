import json
import os

def main():
    dir_path = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(dir_path, "questions.json")
    output_path = os.path.join(dir_path, "index.html")
    
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found. Please run parse_questions.py first.")
        return
        
    with open(json_path, "r", encoding="utf-8") as f:
        questions = json.load(f)
        
    print(f"Loaded {len(questions)} questions from JSON.")
    
    # HTML and CSS template
    html_template = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>马原复习助手</title>
    <style>
        /* CSS Reset & Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Noto+Sans+SC:wght@300;400;500;700&display=swap');

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            user-select: none;
            -webkit-user-drag: none;
        }

        body {
            font-family: 'Outfit', 'Noto Sans SC', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background-color: #0b0f19;
            color: #f1f5f9;
            min-height: 100vh;
            overflow-x: hidden;
            display: flex;
            flex-direction: column;
        }

        /* Scrollbar styling */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #0b0f19;
        }
        ::-webkit-scrollbar-thumb {
            background: #1e293b;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #334155;
        }

        /* Color Variables */
        :root {
            --bg-dark: #0b0f19;
            --card-bg: #111827;
            --card-border: rgba(255, 255, 255, 0.05);
            --primary: #6366f1; /* Indigo */
            --primary-hover: #4f46e5;
            --success: #10b981; /* Emerald */
            --error: #ef4444; /* Red */
            --warning: #f59e0b; /* Amber */
            --info: #0ea5e9; /* Sky */
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            
            --gradient-primary: linear-gradient(135deg, #4f46e5 0%, #06b6d4 100%);
            --gradient-danger: linear-gradient(135deg, #ef4444 0%, #ec4899 100%);
            --gradient-success: linear-gradient(135deg, #10b981 0%, #3b82f6 100%);
            --gradient-accent: linear-gradient(135deg, #8b5cf6 0%, #d946ef 100%);
        }

        /* Layout Container */
        .container {
            width: 100%;
            max-width: 1280px;
            margin: 0 auto;
            padding: 24px;
            flex: 1;
            display: flex;
            flex-direction: column;
        }

        /* Header Navigation */
        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 16px 0;
            border-bottom: 1px solid var(--card-border);
            margin-bottom: 24px;
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 12px;
            font-size: 20px;
            font-weight: 700;
            background: var(--gradient-primary);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: 0.5px;
        }

        .logo svg {
            width: 28px;
            height: 28px;
            stroke: #4f46e5;
            fill: none;
        }

        .header-actions {
            display: flex;
            align-items: center;
            gap: 16px;
        }

        .btn-reset {
            background: rgba(239, 68, 68, 0.1);
            color: #f87171;
            border: 1px solid rgba(239, 68, 68, 0.2);
            padding: 8px 16px;
            border-radius: 8px;
            font-size: 14px;
            cursor: pointer;
            transition: all 0.2s ease;
            font-weight: 500;
        }
        .btn-reset:hover {
            background: rgba(239, 68, 68, 0.2);
            transform: translateY(-2px);
        }

        /* App Views */
        .view {
            display: none;
            flex-direction: column;
            gap: 24px;
            animation: fadeIn 0.4s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        .view.active {
            display: flex;
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        /* DASHBOARD VIEW */
        .dashboard-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }

        .welcome-card {
            grid-column: 1 / -1;
            background: linear-gradient(135deg, rgba(79, 70, 229, 0.1) 0%, rgba(6, 182, 212, 0.05) 100%);
            border: 1px solid rgba(99, 102, 241, 0.2);
            border-radius: 16px;
            padding: 32px;
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .welcome-card::after {
            content: '';
            position: absolute;
            top: -50px;
            right: -50px;
            width: 200px;
            height: 200px;
            background: radial-gradient(circle, rgba(99, 102, 241, 0.15) 0%, rgba(99, 102, 241, 0) 70%);
            border-radius: 50%;
            pointer-events: none;
        }

        .welcome-card h1 {
            font-size: 28px;
            font-weight: 700;
            color: var(--text-primary);
        }

        .welcome-card p {
            color: var(--text-secondary);
            max-width: 600px;
            line-height: 1.6;
        }

        .stat-badge-container {
            display: flex;
            gap: 12px;
            margin-top: 8px;
        }

        .stat-badge {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--card-border);
            border-radius: 20px;
            padding: 6px 16px;
            font-size: 13px;
            color: var(--text-secondary);
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .stat-badge span {
            color: var(--text-primary);
            font-weight: 600;
        }

        /* Stats Cards */
        .stat-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 16px;
            position: relative;
            transition: all 0.3s ease;
        }

        .stat-card:hover {
            border-color: rgba(255, 255, 255, 0.1);
            transform: translateY(-2px);
        }

        .stat-card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .stat-title {
            font-size: 14px;
            color: var(--text-secondary);
            font-weight: 500;
        }

        .stat-icon {
            width: 40px;
            height: 40px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .icon-blue { background: rgba(14, 165, 233, 0.1); color: #0ea5e9; }
        .icon-purple { background: rgba(139, 92, 246, 0.1); color: #8b5cf6; }
        .icon-red { background: rgba(239, 68, 68, 0.1); color: #ef4444; }
        .icon-green { background: rgba(16, 185, 129, 0.1); color: #10b981; }

        .stat-value {
            font-size: 36px;
            font-weight: 700;
            color: var(--text-primary);
            line-height: 1.2;
        }

        .progress-bar-container {
            width: 100%;
            height: 8px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 4px;
            overflow: hidden;
            position: relative;
        }

        .progress-bar-fill {
            height: 100%;
            background: var(--gradient-primary);
            width: 0%;
            transition: width 0.8s cubic-bezier(0.16, 1, 0.3, 1);
        }

        /* Mode Selection Cards */
        .modes-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 8px;
        }

        .mode-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 24px;
            cursor: pointer;
            display: flex;
            flex-direction: column;
            gap: 16px;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            position: relative;
            overflow: hidden;
        }

        .mode-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: transparent;
            transition: background 0.3s ease;
        }

        .mode-card:hover {
            background: rgba(255, 255, 255, 0.02);
            border-color: rgba(255, 255, 255, 0.1);
            transform: translateY(-4px);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.3);
        }

        .mode-card.mode-seq:hover::before { background: #6366f1; }
        .mode-card.mode-rand:hover::before { background: #8b5cf6; }
        .mode-card.mode-exam:hover::before { background: #10b981; }
        .mode-card.mode-mistakes:hover::before { background: #ef4444; }

        .mode-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .mode-icon-box {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .mode-seq .mode-icon-box { background: rgba(99, 102, 241, 0.1); color: #6366f1; }
        .mode-rand .mode-icon-box { background: rgba(139, 92, 246, 0.1); color: #8b5cf6; }
        .mode-exam .mode-icon-box { background: rgba(16, 185, 129, 0.1); color: #10b981; }
        .mode-mistakes .mode-icon-box { background: rgba(239, 68, 68, 0.1); color: #ef4444; }

        .mode-name {
            font-size: 18px;
            font-weight: 700;
            color: var(--text-primary);
        }

        .mode-desc {
            font-size: 13px;
            color: var(--text-secondary);
            line-height: 1.5;
        }

        .mode-meta {
            font-size: 12px;
            color: var(--text-secondary);
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: auto;
            padding-top: 12px;
            border-top: 1px solid rgba(255, 255, 255, 0.03);
        }

        .mode-meta span {
            font-weight: 600;
            color: var(--text-primary);
        }

        /* PRACTICE & EXAM VIEW */
        .workspace-layout {
            display: grid;
            grid-template-columns: 1fr 320px;
            gap: 24px;
            align-items: start;
        }

        @media (max-width: 968px) {
            .workspace-layout {
                grid-template-columns: 1fr;
            }
        }

        .main-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 32px;
            min-height: 480px;
            display: flex;
            flex-direction: column;
            gap: 24px;
            position: relative;
        }

        .card-header-status {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding-bottom: 16px;
            border-bottom: 1px solid var(--card-border);
        }

        .type-badge {
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            letter-spacing: 0.5px;
        }

        .badge-pd { background: rgba(14, 165, 233, 0.1); color: #38bdf8; border: 1px solid rgba(14, 165, 233, 0.2); }
        .badge-dx { background: rgba(139, 92, 246, 0.1); color: #a78bfa; border: 1px solid rgba(139, 92, 246, 0.2); }
        .badge-mx { background: rgba(217, 70, 239, 0.1); color: #f472b6; border: 1px solid rgba(217, 70, 239, 0.2); }

        .progress-indicator {
            font-size: 14px;
            color: var(--text-secondary);
            font-weight: 500;
        }

        .progress-indicator span {
            color: var(--text-primary);
            font-weight: 600;
        }

        .question-box {
            display: flex;
            flex-direction: column;
            gap: 16px;
        }

        .question-text {
            font-size: 18px;
            font-weight: 500;
            line-height: 1.6;
            color: var(--text-primary);
        }

        .choices-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .choice-item {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 16px 20px;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 16px;
            transition: all 0.2s ease;
            position: relative;
        }

        .choice-item:hover {
            background: rgba(255, 255, 255, 0.04);
            border-color: rgba(255, 255, 255, 0.1);
            transform: translateX(4px);
        }

        .choice-item.selected {
            border-color: var(--primary);
            background: rgba(99, 102, 241, 0.05);
        }

        .choice-letter {
            width: 28px;
            height: 28px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid var(--card-border);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 13px;
            font-weight: 600;
            transition: all 0.2s ease;
            flex-shrink: 0;
        }

        .choice-item:hover .choice-letter {
            background: rgba(255, 255, 255, 0.1);
        }

        .choice-item.selected .choice-letter {
            background: var(--primary);
            border-color: var(--primary);
            color: white;
        }

        /* Success & Error Option Styles */
        .choice-item.correct {
            border-color: var(--success) !important;
            background: rgba(16, 185, 129, 0.05) !important;
        }
        .choice-item.correct .choice-letter {
            background: var(--success) !important;
            border-color: var(--success) !important;
            color: white !important;
        }

        .choice-item.incorrect {
            border-color: var(--error) !important;
            background: rgba(239, 68, 68, 0.05) !important;
        }
        .choice-item.incorrect .choice-letter {
            background: var(--error) !important;
            border-color: var(--error) !important;
            color: white !important;
        }

        .choice-text {
            font-size: 15px;
            line-height: 1.5;
            color: var(--text-primary);
        }

        /* Action Toolbar */
        .action-toolbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-top: auto;
            padding-top: 24px;
            border-top: 1px solid var(--card-border);
            gap: 12px;
            flex-wrap: wrap;
        }

        .btn {
            padding: 12px 24px;
            border-radius: 10px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
            display: flex;
            align-items: center;
            gap: 8px;
            border: 1px solid transparent;
        }

        .btn:hover {
            transform: translateY(-2px);
        }

        .btn:active {
            transform: translateY(0);
        }

        .btn-primary {
            background: var(--primary);
            color: white;
        }
        .btn-primary:hover {
            background: var(--primary-hover);
        }

        .btn-secondary {
            background: rgba(255, 255, 255, 0.03);
            color: var(--text-primary);
            border: 1px solid var(--card-border);
        }
        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.06);
            border-color: rgba(255, 255, 255, 0.1);
        }

        .btn-bookmark {
            padding: 12px;
            border-radius: 10px;
            cursor: pointer;
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--card-border);
            color: var(--text-secondary);
            transition: all 0.2s ease;
        }

        .btn-bookmark:hover {
            background: rgba(245, 158, 11, 0.1);
            border-color: rgba(245, 158, 11, 0.3);
            color: var(--warning);
            transform: translateY(-2px);
        }

        .btn-bookmark.active {
            background: rgba(245, 158, 11, 0.15);
            border-color: var(--warning);
            color: var(--warning);
        }

        .btn-bookmark svg {
            width: 20px;
            height: 20px;
            fill: none;
            stroke: currentColor;
            stroke-width: 2px;
        }
        .btn-bookmark.active svg {
            fill: currentColor;
        }

        /* Explanation Panel */
        .explanation-panel {
            background: rgba(14, 165, 233, 0.03);
            border: 1px solid rgba(14, 165, 233, 0.15);
            border-radius: 12px;
            padding: 20px;
            display: none;
            flex-direction: column;
            gap: 8px;
            animation: slideDown 0.3s ease forwards;
        }

        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .exp-header {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 14px;
            font-weight: 700;
            color: var(--info);
        }

        .exp-ans {
            font-size: 15px;
            font-weight: 600;
            color: var(--text-primary);
        }

        .exp-ans span {
            color: var(--success);
        }

        /* Sidebar navigation */
        .sidebar-card {
            background-color: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 24px;
            max-height: 600px;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }

        .sidebar-title {
            font-size: 16px;
            font-weight: 700;
            color: var(--text-primary);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .questions-grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 8px;
            overflow-y: auto;
            padding-right: 4px;
        }

        .grid-num {
            height: 36px;
            border-radius: 8px;
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid var(--card-border);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 13px;
            font-weight: 600;
            color: var(--text-secondary);
            cursor: pointer;
            transition: all 0.15s ease;
        }

        .grid-num:hover {
            background: rgba(255, 255, 255, 0.05);
            border-color: rgba(255, 255, 255, 0.1);
        }

        .grid-num.current {
            border-color: var(--primary);
            color: var(--primary);
            background: rgba(99, 102, 241, 0.05);
        }

        .grid-num.correct {
            background: rgba(16, 185, 129, 0.1);
            border-color: rgba(16, 185, 129, 0.2);
            color: var(--success);
        }

        .grid-num.incorrect {
            background: rgba(239, 68, 68, 0.1);
            border-color: rgba(239, 68, 68, 0.2);
            color: var(--error);
        }
        
        .grid-num.unanswered {
            background: rgba(255, 255, 255, 0.02);
        }

        /* EXAM VIEW SPECIFIC */
        .exam-timer-card {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(59, 130, 246, 0.05) 100%);
            border: 1px solid rgba(16, 185, 129, 0.2);
            padding: 16px 20px;
            border-radius: 12px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-weight: 600;
        }

        .timer-display {
            font-family: monospace;
            font-size: 20px;
            color: var(--success);
            letter-spacing: 1px;
            animation: pulse 1s infinite alternate;
        }

        @keyframes pulse {
            from { opacity: 0.8; }
            to { opacity: 1; }
        }

        /* MODAL OVERLAYS */
        .modal-overlay {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.85);
            backdrop-filter: blur(8px);
            z-index: 100;
            display: none;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }

        .modal-content {
            background: var(--card-bg);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 20px;
            padding: 32px;
            max-width: 480px;
            width: 100%;
            display: flex;
            flex-direction: column;
            gap: 20px;
            text-align: center;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
            animation: modalScale 0.3s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        @keyframes modalScale {
            from {
                opacity: 0;
                transform: scale(0.95);
            }
            to {
                opacity: 1;
                transform: scale(1);
            }
        }

        .modal-title {
            font-size: 22px;
            font-weight: 700;
            color: var(--text-primary);
        }

        .modal-desc {
            font-size: 14px;
            color: var(--text-secondary);
            line-height: 1.6;
        }

        .modal-actions {
            display: flex;
            gap: 12px;
            justify-content: center;
        }

        .modal-icon {
            width: 64px;
            height: 64px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto;
        }

        .modal-icon-success { background: rgba(16, 185, 129, 0.1); color: var(--success); }
        .modal-icon-warning { background: rgba(245, 158, 11, 0.1); color: var(--warning); }

        .score-value {
            font-size: 48px;
            font-weight: 700;
            color: var(--success);
            margin: 8px 0;
        }

        /* Float Back Button */
        .btn-back {
            align-self: flex-start;
            margin-bottom: 12px;
        }

        /* Chapter select styling */
        .chapter-select-item {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 16px;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
            transition: all 0.2s ease;
            gap: 16px;
        }

        .chapter-select-item:hover {
            background: rgba(255, 255, 255, 0.05);
            border-color: rgba(99, 102, 241, 0.3);
            transform: translateY(-2px);
        }

        .chapter-info {
            display: flex;
            flex-direction: column;
            gap: 6px;
            flex: 1;
            text-align: left;
        }

        .chapter-name-txt {
            font-size: 15px;
            font-weight: 600;
            color: var(--text-primary);
        }

        .chapter-progress-wrapper {
            display: flex;
            align-items: center;
            gap: 8px;
            width: 100%;
        }

        .chapter-progress-bar {
            height: 6px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 3px;
            flex: 1;
            overflow: hidden;
        }

        .chapter-progress-fill {
            height: 100%;
            background: var(--gradient-primary);
            width: 0%;
            transition: width 0.3s ease;
        }

        .chapter-pct {
            font-size: 12px;
            color: var(--text-secondary);
            font-weight: 500;
            width: 90px;
            text-align: right;
        }
    </style>
</head>
<body>

    <div class="container">
        <!-- HEADER -->
        <header>
            <div class="logo">
                <svg viewBox="0 0 24 24" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"></path>
                </svg>
                <span>马原复习助手</span>
            </div>
            <div class="header-actions">
                <select id="global-edition-select" onchange="changeGlobalEdition()" style="background: rgba(99, 102, 241, 0.08); color: #a78bfa; border: 1px solid rgba(99, 102, 241, 0.2); padding: 8px 12px; border-radius: 8px; font-size: 13px; font-weight: 600; outline: none; cursor: pointer; transition: all 0.2s ease; margin-right: 8px;">
                    <option value="focus">🎯 核心重点版 (153题)</option>
                    <option value="accelerated">⚡ 极速通关版 (259题)</option>
                    <option value="full" selected>📚 完整去重版 (409题)</option>
                </select>
                <button class="btn-reset" onclick="confirmResetProgress()">重置所有学习数据</button>
            </div>
        </header>

        <!-- DASHBOARD VIEW -->
        <div id="view-dashboard" class="view active">
            <!-- Welcome Banner -->
            <div class="welcome-card">
                <h1>欢迎使用马原复习助手</h1>
                <p id="welcome-desc">根据大数据去重，本题库已自动从 103 页的 980+ 道原题中为您**精简过滤并去重**，提炼出了 409 道唯一的核心考题。不再重复劳动，让学习效率倍增！</p>
                <div class="stat-badge-container">
                    <div class="stat-badge">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
                        题库总计：<span id="welcome-total-count">409 题</span>
                    </div>
                    <div class="stat-badge">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
                        建议用时：<span id="welcome-suggested-time">3 - 5 小时</span>
                    </div>
                </div>
            </div>

            <!-- Stats grid -->
            <div class="dashboard-grid">
                <!-- Stat 1 -->
                <div class="stat-card">
                    <div class="stat-card-header">
                        <span class="stat-title">刷题进度 (已答/总题)</span>
                        <div class="stat-icon icon-blue">
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
                        </div>
                    </div>
                    <div class="stat-value" id="stats-progress">0 / 409</div>
                    <div class="progress-bar-container">
                        <div class="progress-bar-fill" id="progress-bar-overall"></div>
                    </div>
                </div>
                <!-- Stat 2 -->
                <div class="stat-card">
                    <div class="stat-card-header">
                        <span class="stat-title">综合正确率</span>
                        <div class="stat-icon icon-green">
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><path d="m9 12 2 2 4-4"></path></svg>
                        </div>
                    </div>
                    <div class="stat-value" id="stats-accuracy">0%</div>
                    <div class="progress-bar-container">
                        <div class="progress-bar-fill" id="progress-bar-accuracy" style="background: var(--gradient-success)"></div>
                    </div>
                </div>
                <!-- Stat 3 -->
                <div class="stat-card">
                    <div class="stat-card-header">
                        <span class="stat-title">错题集本</span>
                        <div class="stat-icon icon-red">
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
                        </div>
                    </div>
                    <div class="stat-value" id="stats-mistakes">0</div>
                    <div class="progress-bar-container">
                        <div class="progress-bar-fill" id="progress-bar-mistakes" style="background: var(--gradient-danger)"></div>
                    </div>
                </div>
            </div>

            <!-- Modes Grid -->
            <h2>选择学习模式</h2>
            <div class="modes-grid">
                <!-- Mode 1 -->
                <div class="mode-card mode-seq" onclick="openChapterSelect()">
                    <div class="mode-header">
                        <div class="mode-icon-box">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"></line><line x1="8" y1="12" x2="21" y2="12"></line><line x1="8" y1="18" x2="21" y2="18"></line><line x1="3" y1="6" x2="3.01" y2="6"></line><line x1="3" y1="12" x2="3.01" y2="12"></line><line x1="3" y1="18" x2="3.01" y2="18"></line></svg>
                        </div>
                    </div>
                    <div class="mode-name">顺序练习模式</div>
                    <div class="mode-desc">按照题库原始编号，循序渐进地刷完所有题目。系统会自动记忆上次做到了第几题。</div>
                    <div class="mode-meta">已完成 <span id="meta-seq-progress">0%</span></div>
                </div>

                <!-- Mode 2 -->
                <div class="mode-card mode-rand" onclick="startRandomPractice()">
                    <div class="mode-header">
                        <div class="mode-icon-box">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="16 3 21 3 21 8"></polyline><line x1="4" y1="20" x2="21" y2="3"></line><polyline points="21 16 21 21 16 21"></polyline><line x1="15" y1="15" x2="21" y2="21"></line><line x1="4" y1="4" x2="9" y2="9"></line></svg>
                        </div>
                    </div>
                    <div class="mode-name">随机打乱练习</div>
                    <div class="mode-desc">随机乱序抽题，打破记忆的顺序依赖，全面考验对马原基础概念的理解。</div>
                    <div class="mode-meta">共计 <span id="meta-rand-total">409 题</span></div>
                </div>

                <!-- Mode 3 -->
                <div class="mode-card mode-exam" onclick="startMockExam()">
                    <div class="mode-header">
                        <div class="mode-icon-box">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22c5.523 0 10-4.477 10-10S17.523 2 12 2 2 6.477 2 12s4.477 10 10 10z"></path><path d="M12 6v6l4 2"></path></svg>
                        </div>
                    </div>
                    <div class="mode-name">模拟统考测试</div>
                    <div class="mode-desc">从题库中随机抽取：8道判断题、22道单选题、10道多选题（共40题，百分制）。限时40分钟，考完出分。</div>
                    <div class="mode-meta">最高分 <span id="meta-exam-highscore">暂无</span></div>
                </div>

                <!-- Mode 4 -->
                <div class="mode-card mode-mistakes" onclick="startMistakesPractice()">
                    <div class="mode-header">
                        <div class="mode-icon-box">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
                        </div>
                    </div>
                    <div class="mode-name">错题本攻坚战</div>
                    <div class="mode-desc">针对之前做错的题目进行反复重做，做对两次可移除出本，定点攻克薄弱环节。</div>
                    <div class="mode-meta">未解决 <span id="meta-mistake-count">0 题</span></div>
                </div>
            </div>
        </div>

        <!-- PRACTICE & EXAM VIEW -->
        <div id="view-practice" class="view">
            <!-- Back Button -->
            <button class="btn btn-secondary btn-back" onclick="exitToDashboard()">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
                返回首页
            </button>
            <h2 id="practice-title" style="font-size: 20px; font-weight: 700; color: var(--text-primary); margin-bottom: 4px;">顺序练习模式</h2>

            <!-- Layout Grid -->
            <div class="workspace-layout">
                <!-- Left Main Content Card -->
                <div class="main-card">
                    <!-- Status Header -->
                    <div class="card-header-status">
                        <span id="q-type-badge" class="type-badge badge-dx">单选题</span>
                        <div id="exam-timer-wrapper" style="display: none;">
                            <div class="exam-timer-card">
                                剩余时间: &nbsp;<span class="timer-display" id="exam-timer-txt">40:00</span>
                            </div>
                        </div>
                        
                        <div style="display: flex; align-items: center; gap: 16px;">
                            <!-- Random settings button -->
                            <div id="random-settings-wrapper" style="display: none; position: relative;">
                                <button class="btn btn-secondary" onclick="toggleRandomSettings()" style="padding: 6px 12px; font-size: 13px; border-radius: 8px;">
                                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 4px; vertical-align: middle;"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
                                    随机设置
                                </button>
                                <div id="random-settings-dropdown" style="display: none; position: absolute; top: calc(100% + 8px); right: 0; background: var(--card-bg); border: 1px solid rgba(255, 255, 255, 0.12); border-radius: 12px; padding: 16px; width: 260px; z-index: 50; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5); backdrop-filter: blur(16px);">
                                    <div style="font-size: 13px; font-weight: 600; margin-bottom: 8px; color: var(--text-primary);">抽题数量</div>
                                    <select id="rand-setting-count" style="width: 100%; background: #1e293b; border: 1px solid var(--card-border); color: white; padding: 6px 10px; border-radius: 6px; font-size: 13px; margin-bottom: 12px; outline: none;">
                                        <option value="5">5 题</option>
                                        <option value="10" selected>10 题</option>
                                        <option value="20">20 题</option>
                                        <option value="30">30 题</option>
                                        <option value="50">50 题</option>
                                        <option value="100">100 题</option>
                                    </select>
                                    
                                    <div style="font-size: 13px; font-weight: 600; margin-bottom: 8px; color: var(--text-primary);">抽取范围</div>
                                    <div id="rand-chapters-checkboxes" style="display: flex; flex-direction: column; gap: 6px; max-height: 150px; overflow-y: auto; margin-bottom: 12px; padding-right: 4px;">
                                        <!-- Checkboxes will be injected -->
                                    </div>
                                    
                                    <button class="btn btn-primary" onclick="applyRandomSettings()" style="width: 100%; padding: 8px; font-size: 13px; justify-content: center; border-radius: 6px;">重新抽取</button>
                                </div>
                            </div>
                            
                            <div class="progress-indicator">
                                题目: <span id="q-current-index">1</span> / <span id="q-total-count">409</span>
                            </div>
                        </div>
                    </div>

                    <!-- Question Container -->
                    <div class="question-box">
                        <div class="question-text" id="question-title">题目正在载入中...</div>
                        
                        <!-- Choices -->
                        <div class="choices-list" id="choices-container">
                            <!-- Injected by JS -->
                        </div>
                    </div>

                    <!-- Multi choice submit alert/info -->
                    <div id="multi-choice-submit-btn-wrapper" style="display: none; justify-content: center; margin-top: 12px;">
                        <button class="btn btn-primary" style="width: 100%; max-width: 300px;" onclick="submitMultiChoiceAnswer()">提交多选答案</button>
                    </div>

                    <!-- Explanation Slide-down -->
                    <div class="explanation-panel" id="explanation-box">
                        <div class="exp-header">
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>
                            核心解析 & 考点提醒
                        </div>
                        <div class="exp-ans">
                            本题标准答案是：<span id="exp-correct-answer">B</span>
                        </div>
                        <p style="font-size: 14px; color: var(--text-secondary); line-height: 1.5; margin-top: 4px;">
                            请仔细比对标准答案，反复记忆选项内容。马原概念重在辨析其所属模块（如唯物史观 vs 主观唯心主义）。
                        </p>
                    </div>

                    <!-- Bottom Nav -->
                    <div class="action-toolbar">
                        <button class="btn btn-secondary" onclick="prevQuestion()">
                            上一题
                        </button>
                        
                        <div style="display: flex; gap: 8px;">
                            <!-- Bookmark button -->
                            <button id="btn-fav" class="btn-bookmark" onclick="toggleBookmarkCurrent()" title="收藏本题">
                                <svg viewBox="0 0 24 24">
                                    <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon>
                                </svg>
                            </button>
                            
                            <!-- Skip/Next button -->
                            <button class="btn btn-primary" onclick="nextQuestion()" id="btn-next-text">
                                下一题
                            </button>
                            
                            <!-- Submit Exam button (Hidden in practice) -->
                            <button class="btn" style="background: var(--success); color: white;" id="btn-submit-exam" onclick="confirmSubmitExam()" style="display: none;">
                                交卷并查看评分
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Right Question Sheet Sidebar -->
                <div class="sidebar-card">
                    <div class="sidebar-title">
                        答题卡 (点击可跳转)
                    </div>
                    <div class="questions-grid" id="sidebar-grid">
                        <!-- Injected by JS -->
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- MODAL 1: CONFIRM RESET -->
    <div class="modal-overlay" id="modal-reset">
        <div class="modal-content">
            <div class="modal-icon modal-icon-warning">
                <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
            </div>
            <div class="modal-title">确定重置所有数据吗？</div>
            <div class="modal-desc">
                这将永久清除您的做题进度、正确率统计、收藏状态以及错题本中的所有错题！操作不可撤销。
            </div>
            <div class="modal-actions">
                <button class="btn btn-secondary" onclick="closeModal('modal-reset')">取消</button>
                <button class="btn" style="background: var(--error); color: white;" onclick="resetProgress()">确定重置</button>
            </div>
        </div>
    </div>

    <!-- MODAL 2: EXAM RESULT -->
    <div class="modal-overlay" id="modal-exam-result">
        <div class="modal-content">
            <div class="modal-icon modal-icon-success">
                <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>
            </div>
            <div class="modal-title">模拟统考测试报告</div>
            <div class="score-value" id="exam-score">85分</div>
            <div class="modal-desc" id="exam-detail-desc">
                恭喜您！本次抽取 40 题中，您答对了 34 题。<br>
                判断题：答对 8/8 题，单选题：答对 18/22 题，多选题：答对 8/10 题。
            </div>
            <div class="modal-actions">
                <button class="btn btn-primary" onclick="exitToDashboardFromExam()">返回首页</button>
            </div>
        </div>
    </div>

    <!-- MODAL 3: SELECT CHAPTER -->
    <div class="modal-overlay" id="modal-chapters">
        <div class="modal-content" style="max-width: 600px; text-align: left;">
            <div class="modal-title" style="text-align: center; margin-bottom: 12px;">请选择练习章节</div>
            <div class="modal-desc" style="text-align: center; margin-bottom: 16px;">
                系统为您根据马原教学大纲自动分流了章节题目，各章节进度会单独保存。
            </div>
            
            <div id="chapters-list-container" style="display: flex; flex-direction: column; gap: 12px; max-height: 400px; overflow-y: auto; padding-right: 4px;">
                <!-- Injected by JS -->
            </div>
            
            <div class="modal-actions" style="margin-top: 16px;">
                <button class="btn btn-secondary" onclick="closeModal('modal-chapters')">返回</button>
            </div>
        </div>
    </div>

    <!-- QUESTIONS DATABASE -->
    <script>
        const ALL_QUESTIONS = /* QUESTIONS_DATA */;
        let QUESTIONS = [];
    </script>

    <!-- CORE JAVASCRIPT -->
    <script>
        // App State
        let currentMode = 'sequential'; // 'sequential', 'random', 'exam', 'mistakes'
        let currentChapter = 'all';     // 'all' or specific chapter name
        let questionsList = [];
        let currentIndex = 0;

        // User answers in active session: map of question_id -> string representation of answer (e.g. 'A', 'BC', '对')
        let userAnswers = {}; 
        
        // Persistent State (Saved in LocalStorage)
        let persistentState = {
            answered: {}, // question_id -> boolean (true if answered in history)
            correctCount: {}, // question_id -> boolean (true if correct in history)
            incorrectCount: {}, // question_id -> boolean (true if ever incorrect)
            bookmarks: [], // array of question_id
            mistakes: [], // array of question_id
            lastSeqIndex: 0,
            lastChapterIndex: {}, // map of chapter_name -> index
            edition: 'full',
            examHighScore: null
        };

        // Exam specific states
        let examTimer = null;
        let examTimeLeft = 2400; // 40 minutes in seconds

        // Filter database based on the chosen edition
        function applyEditionFilter(editionKey) {
            persistentState.edition = editionKey;
            
            if (editionKey === 'focus') {
                QUESTIONS = ALL_QUESTIONS.filter(q => q.frequency >= 3);
            } else if (editionKey === 'accelerated') {
                QUESTIONS = ALL_QUESTIONS.filter(q => q.frequency >= 2);
            } else {
                QUESTIONS = ALL_QUESTIONS.filter(q => q.frequency >= 1); // 'full'
            }
            
            // Sync dropdown value
            const selectEl = document.getElementById('global-edition-select');
            if (selectEl) {
                selectEl.value = editionKey;
            }
            
            // Update welcome card content dynamically
            const descEl = document.getElementById('welcome-desc');
            const totalEl = document.getElementById('welcome-total-count');
            const timeEl = document.getElementById('welcome-suggested-time');
            if (descEl && totalEl) {
                const total = QUESTIONS.length;
                totalEl.innerText = `${total} 题`;
                
                if (editionKey === 'focus') {
                    descEl.innerHTML = "您已选择 <strong>🎯 核心重点版</strong>。本版本仅保留出现频率最高（重合频次 &ge; 3）的 153 道最核心题目，用最少的时间精力和刷题，换取最大的重点考点覆盖！";
                    if (timeEl) timeEl.innerText = "1.5 - 2 小时";
                } else if (editionKey === 'accelerated') {
                    descEl.innerHTML = "您已选择 <strong>⚡ 极速通关版</strong>。本版本保留了重合频次 &ge; 2 的 259 道高频必背题目，在保证覆盖度的同时，极大精简无意义的刷题负担。";
                    if (timeEl) timeEl.innerText = "2 - 3.5 小时";
                } else {
                    descEl.innerHTML = "根据大数据去重，本题库已自动从 103 页的 980+ 道原题中为您**精简过滤并去重**，提炼出了 409 道唯一的核心考题。不再重复劳动，让学习效率倍增！";
                    if (timeEl) timeEl.innerText = "3 - 5 小时";
                }
            }
            
            // Update random mode total questions label
            const randTotalEl = document.getElementById('meta-rand-total');
            if (randTotalEl) {
                randTotalEl.innerText = `${QUESTIONS.length} 题`;
            }
        }

        // Global Edition change handler
        function changeGlobalEdition() {
            const selectEl = document.getElementById('global-edition-select');
            const selectedVal = selectEl.value;
            
            if (currentMode === 'exam') {
                if (!confirm("正在进行模拟测试，切换版本将终止测试，确定吗？")) {
                    selectEl.value = persistentState.edition;
                    return;
                }
                if (examTimer) {
                    clearInterval(examTimer);
                    examTimer = null;
                }
            } else if (currentMode === 'sequential' || currentMode === 'random' || currentMode === 'mistakes') {
                if (!confirm("正在进行练习，切换版本将返回首页并刷新进度，确定吗？")) {
                    selectEl.value = persistentState.edition;
                    return;
                }
            }
            
            applyEditionFilter(selectedVal);
            saveState();
            
            showView('view-dashboard');
            updateStatsUI();
        }

        // Load Persistent State on boot
        function loadState() {
            const saved = localStorage.getItem('mayuan_practice_state_v1');
            if (saved) {
                try {
                    const parsed = JSON.parse(saved);
                    persistentState = { ...persistentState, ...parsed };
                    if (!persistentState.lastChapterIndex) {
                        persistentState.lastChapterIndex = {};
                    }
                } catch (e) {
                    console.error("Failed to load state", e);
                }
            }
            
            // Apply filtered database based on saved/default edition
            applyEditionFilter(persistentState.edition || 'full');
            
            updateStatsUI();
        }

        // Save Persistent State
        function saveState() {
            localStorage.setItem('mayuan_practice_state_v1', JSON.stringify(persistentState));
            updateStatsUI();
        }

        // Update stats on Dashboard
        function updateStatsUI() {
            const totalQuestions = QUESTIONS.length;
            
            // Filter historical data to match only questions in the active pool
            const activeIds = new Set(QUESTIONS.map(q => q.id.toString()));
            
            const answeredIds = Object.keys(persistentState.answered).filter(id => activeIds.has(id));
            const answeredCount = answeredIds.length;
            
            // Progress Percent
            const progressPercent = totalQuestions > 0 ? Math.min(100, Math.round((answeredCount / totalQuestions) * 100)) : 0;
            document.getElementById('stats-progress').innerText = `${answeredCount} / ${totalQuestions}`;
            document.getElementById('progress-bar-overall').style.width = `${progressPercent}%`;
            
            // Accuracy
            let correctNum = 0;
            answeredIds.forEach(id => {
                if (persistentState.correctCount[id]) correctNum++;
            });
            const accuracyPercent = answeredCount > 0 ? Math.round((correctNum / answeredCount) * 100) : 0;
            document.getElementById('stats-accuracy').innerText = `${accuracyPercent}%`;
            document.getElementById('progress-bar-accuracy').style.width = `${accuracyPercent}%`;
            
            // Mistakes count
            const activeMistakes = persistentState.mistakes.filter(id => activeIds.has(id.toString()));
            const mistakesCount = activeMistakes.length;
            
            document.getElementById('stats-mistakes').innerText = mistakesCount;
            // Let's use 100 as a denominator or dynamically scale
            const mistakesPercent = Math.min(100, Math.round((mistakesCount / Math.max(1, answeredCount)) * 100));
            document.getElementById('progress-bar-mistakes').style.width = `${mistakesPercent}%`;

            // Metas update
            document.getElementById('meta-seq-progress').innerText = `${progressPercent}%`;
            document.getElementById('meta-mistake-count').innerText = `${mistakesCount} 题`;
            
            const examScoreTxt = persistentState.examHighScore !== null ? `${persistentState.examHighScore}分` : "暂无";
            document.getElementById('meta-exam-highscore').innerText = examScoreTxt;
        }

        // Navigation
        function showView(viewId) {
            document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
            document.getElementById(viewId).classList.add('active');
        }

        function exitToDashboard() {
            // Stop timer if exam is active
            if (currentMode === 'exam' && examTimer) {
                if (!confirm("正在进行模拟测试，确定退出吗？当前进度不会保存。")) {
                    return;
                }
                clearInterval(examTimer);
                examTimer = null;
            }
            showView('view-dashboard');
            updateStatsUI();
        }

        function exitToDashboardFromExam() {
            closeModal('modal-exam-result');
            showView('view-dashboard');
            updateStatsUI();
        }

        // Reset progress confirmation
        function confirmResetProgress() {
            openModal('modal-reset');
        }

        function resetProgress() {
            localStorage.removeItem('mayuan_practice_state_v1');
            persistentState = {
                answered: {},
                correctCount: {},
                incorrectCount: {},
                bookmarks: [],
                mistakes: [],
                lastSeqIndex: 0,
                lastChapterIndex: {},
                edition: 'full',
                examHighScore: null
            };
            closeModal('modal-reset');
            applyEditionFilter('full');
            saveState();
        }

        // Chapter Select Overlay Handler
        function openChapterSelect() {
            const container = document.getElementById('chapters-list-container');
            container.innerHTML = '';
            
            const chapterCounts = {};
            const chapterAnswered = {};
            
            QUESTIONS.forEach(q => {
                const ch = q.chapter || "第一章：唯物论与唯物辩证法";
                chapterCounts[ch] = (chapterCounts[ch] || 0) + 1;
                if (persistentState.answered[q.id]) {
                    chapterAnswered[ch] = (chapterAnswered[ch] || 0) + 1;
                }
            });
            
            const allTotal = QUESTIONS.length;
            const allAnswered = Object.keys(persistentState.answered).length;
            const allPct = allTotal > 0 ? Math.round((allAnswered / allTotal) * 100) : 0;
            
            container.appendChild(createChapterSelectItem("全部章节", allTotal, allAnswered, allPct, "all"));
            
            const sortedChapters = [
                "导论与马克思主义基本概况",
                "第一章：唯物论与唯物辩证法",
                "第二章：实践与认识论",
                "第三章：历史唯物主义 (唯物史观)",
                "第四、五章：资本主义及政治经济学",
                "第六、七章：社会主义与共产主义"
            ];
            
            sortedChapters.forEach(ch => {
                const total = chapterCounts[ch] || 0;
                const answered = chapterAnswered[ch] || 0;
                const pct = total > 0 ? Math.round((answered / total) * 100) : 0;
                container.appendChild(createChapterSelectItem(ch, total, answered, pct, ch));
            });
            
            openModal('modal-chapters');
        }
        
        function createChapterSelectItem(name, total, answered, pct, key) {
            const div = document.createElement('div');
            div.className = 'chapter-select-item';
            div.onclick = () => {
                closeModal('modal-chapters');
                enterSequentialPractice(key);
            };
            
            const info = document.createElement('div');
            info.className = 'chapter-info';
            
            const nameTxt = document.createElement('div');
            nameTxt.className = 'chapter-name-txt';
            nameTxt.innerText = name;
            
            const progWrapper = document.createElement('div');
            progWrapper.className = 'chapter-progress-wrapper';
            
            const progBar = document.createElement('div');
            progBar.className = 'chapter-progress-bar';
            
            const fill = document.createElement('div');
            fill.className = 'chapter-progress-fill';
            fill.style.width = `${pct}%`;
            
            progBar.appendChild(fill);
            
            const pctTxt = document.createElement('div');
            pctTxt.className = 'chapter-pct';
            pctTxt.innerText = `${answered} / ${total} (${pct}%)`;
            
            progWrapper.appendChild(progBar);
            progWrapper.appendChild(pctTxt);
            
            info.appendChild(nameTxt);
            info.appendChild(progWrapper);
            
            const arrow = document.createElement('div');
            arrow.style.color = 'var(--primary)';
            arrow.innerHTML = `<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>`;
            
            div.appendChild(info);
            div.appendChild(arrow);
            return div;
        }

        // Enter Sequential Practice Mode
        function enterSequentialPractice(chapterKey) {
            currentMode = 'sequential';
            currentChapter = chapterKey;
            
            if (chapterKey === 'all') {
                questionsList = [...QUESTIONS];
                currentIndex = persistentState.lastSeqIndex || 0;
            } else {
                questionsList = QUESTIONS.filter(q => q.chapter === chapterKey);
                if (!persistentState.lastChapterIndex) {
                    persistentState.lastChapterIndex = {};
                }
                currentIndex = persistentState.lastChapterIndex[chapterKey] || 0;
            }
            
            if (currentIndex >= questionsList.length) {
                currentIndex = 0;
            }
            
            // Reset active answer buffer for the session
            userAnswers = {};
            
            setupPracticeUI();
            showView('view-practice');
        }

        // Start Random Practice Mode
        function startRandomPractice() {
            currentMode = 'random';
            userAnswers = {};
            
            // Set default settings
            document.getElementById('rand-setting-count').value = "10";
            
            // Populate checkboxes on boot if not done, or populate here
            populateRandomChaptersCheckboxes();
            
            // Default select all chapters
            const checkboxes = document.querySelectorAll('.rand-chapter-chk');
            checkboxes.forEach(chk => chk.checked = true);
            
            // Generate
            generateRandomQuestions();
            
            showView('view-practice');
        }

        function populateRandomChaptersCheckboxes() {
            const container = document.getElementById('rand-chapters-checkboxes');
            container.innerHTML = '';
            
            const chaptersSet = new Set();
            QUESTIONS.forEach(q => {
                if (q.chapter) chaptersSet.add(q.chapter);
            });
            
            const sortedChapters = [
                "导论与马克思主义基本概况",
                "第一章：唯物论与唯物辩证法",
                "第二章：实践与认识论",
                "第三章：历史唯物主义 (唯物史观)",
                "第四、五章：资本主义及政治经济学",
                "第六、七章：社会主义与共产主义"
            ];
            
            sortedChapters.forEach((ch, idx) => {
                if (chaptersSet.has(ch)) {
                    const label = document.createElement('label');
                    label.style.display = 'flex';
                    label.style.alignItems = 'center';
                    label.style.gap = '8px';
                    label.style.fontSize = '12px';
                    label.style.color = 'var(--text-secondary)';
                    label.style.cursor = 'pointer';
                    label.style.marginBottom = '4px';
                    
                    const chk = document.createElement('input');
                    chk.type = 'checkbox';
                    chk.className = 'rand-chapter-chk';
                    chk.value = ch;
                    chk.checked = true;
                    
                    const span = document.createElement('span');
                    span.innerText = ch;
                    
                    label.appendChild(chk);
                    label.appendChild(span);
                    container.appendChild(label);
                }
            });
        }

        function generateRandomQuestions() {
            const count = parseInt(document.getElementById('rand-setting-count').value) || 10;
            
            // Get checked chapters
            const checkedChapters = [];
            document.querySelectorAll('.rand-chapter-chk').forEach(chk => {
                if (chk.checked) checkedChapters.push(chk.value);
            });
            
            if (checkedChapters.length === 0) {
                alert("请至少选择一个章节！");
                return false;
            }
            
            // Filter questions by selected chapters
            const pool = QUESTIONS.filter(q => checkedChapters.includes(q.chapter));
            
            if (pool.length === 0) {
                alert("选中的章节中没有题目！");
                return false;
            }
            
            // Shuffle pool and select 'count' questions
            questionsList = [...pool].sort(() => Math.random() - 0.5).slice(0, count);
            currentIndex = 0;
            
            userAnswers = {};
            setupPracticeUI();
            return true;
        }

        function toggleRandomSettings() {
            const dropdown = document.getElementById('random-settings-dropdown');
            const isVisible = dropdown.style.display === 'block';
            dropdown.style.display = isVisible ? 'none' : 'block';
        }
        
        function applyRandomSettings() {
            if (generateRandomQuestions()) {
                document.getElementById('random-settings-dropdown').style.display = 'none';
            }
        }

        // Start Mistakes practice Mode
        function startMistakesPractice() {
            if (persistentState.mistakes.length === 0) {
                alert("错题本为空！快去刷题积累错题吧！");
                return;
            }
            currentMode = 'mistakes';
            
            // Map mistakes ids to actual questions
            const mistakesSet = new Set(persistentState.mistakes);
            questionsList = QUESTIONS.filter(q => mistakesSet.has(q.id));
            currentIndex = 0;
            
            userAnswers = {};
            
            setupPracticeUI();
            showView('view-practice');
        }

        // Start Mock Exam Mode
        function startMockExam() {
            currentMode = 'exam';
            userAnswers = {};
            
            // Select questions: 8 判断, 22 单选, 10 多选
            const pdList = QUESTIONS.filter(q => q.section_type === '判断题').sort(() => Math.random() - 0.5);
            const dxList = QUESTIONS.filter(q => q.section_type === '单选题').sort(() => Math.random() - 0.5);
            const mxList = QUESTIONS.filter(q => q.section_type === '多选题').sort(() => Math.random() - 0.5);
            
            if (pdList.length < 8 || dxList.length < 22 || mxList.length < 10) {
                alert("题库数量不足，无法开启模拟考试。");
                return;
            }
            
            questionsList = [
                ...pdList.slice(0, 8),
                ...dxList.slice(0, 22),
                ...mxList.slice(0, 10)
            ];
            
            currentIndex = 0;
            
            // Set up exam timer
            examTimeLeft = 2400; // 40 mins
            document.getElementById('exam-timer-wrapper').style.display = 'block';
            document.getElementById('exam-timer-txt').innerText = "40:00";
            
            if (examTimer) clearInterval(examTimer);
            examTimer = setInterval(() => {
                examTimeLeft--;
                if (examTimeLeft <= 0) {
                    clearInterval(examTimer);
                    examTimer = null;
                    alert("考试时间已到，系统自动交卷！");
                    submitExam();
                } else {
                    const mins = Math.floor(examTimeLeft / 60);
                    const secs = examTimeLeft % 60;
                    document.getElementById('exam-timer-txt').innerText = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
                }
            }, 1000);
            
            setupPracticeUI();
            showView('view-practice');
        }

        // Prepare the Practice screen
        function setupPracticeUI() {
            document.getElementById('q-total-count').innerText = questionsList.length;
            
            // Set practice title based on mode and chapter
            const titleEl = document.getElementById('practice-title');
            if (currentMode === 'sequential') {
                if (currentChapter === 'all') {
                    titleEl.innerText = "顺序练习模式 (全部章节)";
                } else {
                    titleEl.innerText = `顺序练习：${currentChapter}`;
                }
            } else if (currentMode === 'random') {
                titleEl.innerText = "随机打乱练习";
            } else if (currentMode === 'exam') {
                titleEl.innerText = "模拟考试测试";
            } else if (currentMode === 'mistakes') {
                titleEl.innerText = "错题本攻坚战";
            }

            // Show/Hide exam elements
            if (currentMode === 'exam') {
                document.getElementById('exam-timer-wrapper').style.display = 'block';
                document.getElementById('btn-submit-exam').style.display = 'block';
                document.getElementById('btn-next-text').innerText = "下一题";
            } else {
                document.getElementById('exam-timer-wrapper').style.display = 'none';
                document.getElementById('btn-submit-exam').style.display = 'none';
                document.getElementById('btn-next-text').innerText = "下一题";
            }
            
            // Show/Hide random settings
            if (currentMode === 'random') {
                document.getElementById('random-settings-wrapper').style.display = 'block';
            } else {
                document.getElementById('random-settings-wrapper').style.display = 'none';
            }
            
            renderSidebarGrid();
            showQuestion(currentIndex);
        }

        // Render Sidebar答题卡
        function renderSidebarGrid() {
            const gridContainer = document.getElementById('sidebar-grid');
            gridContainer.innerHTML = '';
            
            questionsList.forEach((q, i) => {
                const item = document.createElement('div');
                item.className = 'grid-num';
                item.innerText = i + 1;
                item.onclick = () => showQuestion(i);
                
                // Color codes
                if (i === currentIndex) {
                    item.classList.add('current');
                }
                
                if (currentMode === 'exam') {
                    // For exam, show if answered (blue background or simple mark)
                    if (userAnswers[q.id] !== undefined) {
                        item.classList.add('correct'); // Just show filled in green to denote answered
                    }
                } else {
                    // For practice modes, show correct / incorrect
                    if (userAnswers[q.id] !== undefined) {
                        const isCorrect = verifyAnswer(q, userAnswers[q.id]);
                        item.classList.add(isCorrect ? 'correct' : 'incorrect');
                    } else if (persistentState.answered[q.id]) {
                        // Historically correct
                        if (persistentState.correctCount[q.id]) {
                            item.classList.add('correct');
                        } else {
                            item.classList.add('incorrect');
                        }
                    }
                }
                
                gridContainer.appendChild(item);
            });
        }

        // Show specific question
        function showQuestion(index) {
            if (index < 0 || index >= questionsList.length) return;
            
            // Save state if in sequential mode
            if (currentMode === 'sequential') {
                if (currentChapter === 'all') {
                    persistentState.lastSeqIndex = index;
                } else {
                    if (!persistentState.lastChapterIndex) {
                        persistentState.lastChapterIndex = {};
                    }
                    persistentState.lastChapterIndex[currentChapter] = index;
                }
                saveState();
            }
            
            // Update current index
            currentIndex = index;
            document.getElementById('q-current-index').innerText = index + 1;
            
            // Update Sidebar current marker
            document.querySelectorAll('.grid-num').forEach((item, idx) => {
                item.classList.remove('current');
                if (idx === index) item.classList.add('current');
            });
            
            const q = questionsList[index];
            
            // Set type badge
            const badge = document.getElementById('q-type-badge');
            badge.innerText = q.section_type;
            badge.className = 'type-badge';
            if (q.section_type === '判断题') badge.classList.add('badge-pd');
            if (q.section_type === '单选题') badge.classList.add('badge-dx');
            if (q.section_type === '多选题') badge.classList.add('badge-mx');
            
            // Set question title
            document.getElementById('question-title').innerText = `${q.question}`;
            
            // Star bookmark status
            const isFav = persistentState.bookmarks.includes(q.id);
            const favBtn = document.getElementById('btn-fav');
            if (isFav) {
                favBtn.classList.add('active');
            } else {
                favBtn.classList.remove('active');
            }
            
            // Choices container setup
            const container = document.getElementById('choices-container');
            container.innerHTML = '';
            
            // Check if user has answered this in this session
            const sessionAnswer = userAnswers[q.id];
            
            if (q.section_type === '判断题') {
                document.getElementById('multi-choice-submit-btn-wrapper').style.display = 'none';
                
                const options = ['对', '错'];
                options.forEach(opt => {
                    const el = createChoiceElement(opt, opt, sessionAnswer, q);
                    container.appendChild(el);
                });
            } else if (q.section_type === '单选题') {
                document.getElementById('multi-choice-submit-btn-wrapper').style.display = 'none';
                
                q.choices.forEach(choice => {
                    const el = createChoiceElement(choice.letter, `${choice.letter}. ${choice.text}`, sessionAnswer, q);
                    container.appendChild(el);
                });
            } else if (q.section_type === '多选题') {
                // Multi choice needs a Submit button if not yet answered
                if (sessionAnswer === undefined && currentMode !== 'exam') {
                    document.getElementById('multi-choice-submit-btn-wrapper').style.display = 'flex';
                } else {
                    document.getElementById('multi-choice-submit-btn-wrapper').style.display = 'none';
                }
                
                q.choices.forEach(choice => {
                    const el = createChoiceElement(choice.letter, `${choice.letter}. ${choice.text}`, sessionAnswer, q, true);
                    container.appendChild(el);
                });
            }
            
            // Explanation panel display
            const expPanel = document.getElementById('explanation-box');
            if (currentMode !== 'exam' && (sessionAnswer !== undefined || persistentState.answered[q.id])) {
                expPanel.style.display = 'flex';
                document.getElementById('exp-correct-answer').innerText = q.answer;
            } else {
                expPanel.style.display = 'none';
            }
            
            // If in sequential mode, check if we reached end
            const nextBtn = document.getElementById('btn-next-text');
            if (index === questionsList.length - 1) {
                nextBtn.innerText = currentMode === 'exam' ? "检查完交卷" : "学完了！";
            } else {
                nextBtn.innerText = "下一题";
            }
        }

        // Helper to create choice items
        function createChoiceElement(val, textContent, sessionAnswer, question, isMulti = false) {
            const div = document.createElement('div');
            div.className = 'choice-item';
            div.dataset.value = val;
            
            const letterBox = document.createElement('div');
            letterBox.className = 'choice-letter';
            letterBox.innerText = val.length === 1 ? val : (val === '对' ? '✔' : '✘');
            
            const textBox = document.createElement('div');
            textBox.className = 'choice-text';
            textBox.innerText = textContent;
            
            div.appendChild(letterBox);
            div.appendChild(textBox);
            
            // Clicking handlers
            if (currentMode === 'exam') {
                // Exam mode allows free toggling
                if (isMulti) {
                    // Check if part of selected
                    const currentSelected = sessionAnswer || "";
                    if (currentSelected.includes(val)) {
                        div.classList.add('selected');
                    }
                    
                    div.onclick = () => {
                        let selected = userAnswers[question.id] || "";
                        if (selected.includes(val)) {
                            selected = selected.replace(val, "");
                        } else {
                            selected += val;
                        }
                        // Sort letters alphabetically for consistency
                        selected = selected.split('').sort().join('');
                        userAnswers[question.id] = selected;
                        
                        // Redraw option selection states locally
                        document.querySelectorAll('.choice-item').forEach(item => {
                            const v = item.dataset.value;
                            if (selected.includes(v)) {
                                item.classList.add('selected');
                            } else {
                                item.classList.remove('selected');
                            }
                        });
                        
                        renderSidebarGrid();
                    };
                } else {
                    if (sessionAnswer === val) {
                        div.classList.add('selected');
                    }
                    
                    div.onclick = () => {
                        userAnswers[question.id] = val;
                        document.querySelectorAll('.choice-item').forEach(item => {
                            item.classList.remove('selected');
                        });
                        div.classList.add('selected');
                        
                        renderSidebarGrid();
                        
                        // Auto-advance after 300ms in single choice during exam
                        setTimeout(() => {
                            if (currentIndex === questionsList.indexOf(question)) {
                                nextQuestion();
                            }
                        }, 300);
                    };
                }
            } else {
                // Practice / Mistakes mode
                const hasAnswered = sessionAnswer !== undefined;
                
                if (hasAnswered) {
                    // Display correct/incorrect highlights
                    const isCorrect = verifyAnswer(question, sessionAnswer);
                    
                    if (isMulti) {
                        const isChoiceCorrect = question.answer.includes(val);
                        const isChoiceSelected = sessionAnswer.includes(val);
                        
                        if (isChoiceSelected) {
                            if (isChoiceCorrect) {
                                div.classList.add('correct');
                            } else {
                                div.classList.add('incorrect');
                            }
                        } else if (isChoiceCorrect) {
                            // Highlight the correct one that wasn't selected
                            div.classList.add('correct');
                        }
                    } else {
                        if (val === question.answer) {
                            div.classList.add('correct');
                        } else if (val === sessionAnswer) {
                            div.classList.add('incorrect');
                        }
                    }
                } else {
                    // Normal state: click to answer
                    div.onclick = () => {
                        if (isMulti) {
                            // Toggle selection
                            div.classList.toggle('selected');
                        } else {
                            // Submit single choice answer
                            processUserAnswer(question, val);
                        }
                    };
                }
            }
            
            return div;
        }

        // Verify if answer string matches correct answer
        function verifyAnswer(q, answerStr) {
            return q.answer.trim() === answerStr.trim();
        }

        // Process User Answer in practice mode
        function processUserAnswer(q, ansVal) {
            userAnswers[q.id] = ansVal;
            
            const isCorrect = verifyAnswer(q, ansVal);
            
            // Update persistent stats
            persistentState.answered[q.id] = true;
            if (isCorrect) {
                persistentState.correctCount[q.id] = true;
                // If correct, remove from mistakes list
                persistentState.mistakes = persistentState.mistakes.filter(id => id !== q.id);
            } else {
                persistentState.correctCount[q.id] = false;
                // Add to mistakes if not already present
                if (!persistentState.mistakes.includes(q.id)) {
                    persistentState.mistakes.push(q.id);
                }
            }
            
            saveState();
            
            // Re-render choices & show explanation panel
            showQuestion(currentIndex);
            renderSidebarGrid();
            
            // Auto advance single choices if correct after 1.2s delay
            if (isCorrect && q.section_type !== '多选题') {
                setTimeout(() => {
                    // Only advance if the user is still on this question
                    if (questionsList[currentIndex].id === q.id) {
                        nextQuestion();
                    }
                }, 1000);
            }
        }

        // Submit Multi-choice answer in practice mode
        function submitMultiChoiceAnswer() {
            const q = questionsList[currentIndex];
            let ans = "";
            document.querySelectorAll('.choice-item.selected').forEach(item => {
                ans += item.dataset.value;
            });
            
            ans = ans.split('').sort().join(''); // Alphabetical sort
            
            if (!ans) {
                alert("请先选择选项！");
                return;
            }
            
            processUserAnswer(q, ans);
        }

        // Question navigation
        function prevQuestion() {
            if (currentIndex > 0) {
                showQuestion(currentIndex - 1);
            }
        }

        function nextQuestion() {
            if (currentIndex < questionsList.length - 1) {
                showQuestion(currentIndex + 1);
            } else {
                if (currentMode === 'exam') {
                    confirmSubmitExam();
                } else {
                    alert("您已完成本组所有练习题目！");
                    exitToDashboard();
                }
            }
        }

        // Bookmarks
        function toggleBookmarkCurrent() {
            const q = questionsList[currentIndex];
            const isBookmarked = persistentState.bookmarks.includes(q.id);
            
            if (isBookmarked) {
                persistentState.bookmarks = persistentState.bookmarks.filter(id => id !== q.id);
                document.getElementById('btn-fav').classList.remove('active');
            } else {
                persistentState.bookmarks.push(q.id);
                document.getElementById('btn-fav').classList.add('active');
            }
            
            saveState();
        }

        // EXAM LOGIC
        function confirmSubmitExam() {
            const total = questionsList.length;
            const answered = Object.keys(userAnswers).length;
            
            let promptMsg = `您共答了 ${answered} / ${total} 道题。`;
            if (answered < total) {
                promptMsg += `还有 ${total - answered} 道题未作答！`;
            }
            promptMsg += "\\n确定要交卷吗？";
            
            if (confirm(promptMsg)) {
                submitExam();
            }
        }

        function submitExam() {
            // Stop timer
            if (examTimer) {
                clearInterval(examTimer);
                examTimer = null;
            }
            
            let correctNum = 0;
            let pdCorrect = 0, pdTotal = 0;
            let dxCorrect = 0, dxTotal = 0;
            let mxCorrect = 0, mxTotal = 0;
            
            questionsList.forEach(q => {
                const userAns = userAnswers[q.id] || "";
                const isCorrect = verifyAnswer(q, userAns);
                
                // Track details
                if (q.section_type === '判断题') {
                    pdTotal++;
                    if (isCorrect) { pdCorrect++; correctNum++; }
                } else if (q.section_type === '单选题') {
                    dxTotal++;
                    if (isCorrect) { dxCorrect++; correctNum++; }
                } else if (q.section_type === '多选题') {
                    mxTotal++;
                    if (isCorrect) { mxCorrect++; correctNum++; }
                }
                
                // Register in global history
                persistentState.answered[q.id] = true;
                if (isCorrect) {
                    persistentState.correctCount[q.id] = true;
                } else {
                    persistentState.correctCount[q.id] = false;
                    if (!persistentState.mistakes.includes(q.id)) {
                        persistentState.mistakes.push(q.id);
                    }
                }
            });
            
            // Calculate score (Scale to 100 points)
            // Judgment: 8 * 2 = 16 pts
            // Single: 22 * 2.5 = 55 pts
            // Multi: 10 * 2.9 = 29 pts
            // Let's just do weighted score:
            // Score = (Correct count / Total count) * 100
            const score = Math.round((correctNum / questionsList.length) * 100);
            
            // Highscore
            if (persistentState.examHighScore === null || score > persistentState.examHighScore) {
                persistentState.examHighScore = score;
            }
            
            saveState();
            
            // Open result modal
            document.getElementById('exam-score').innerText = `${score}分`;
            document.getElementById('exam-detail-desc').innerHTML = `
                抽取 40 题中，您答对了 <strong>${correctNum}</strong> 题。<br>
                · 判断题（8题）：答对 <strong>${pdCorrect}/${pdTotal}</strong> 题<br>
                · 单选题（22题）：答对 <strong>${dxCorrect}/${dxTotal}</strong> 题<br>
                · 多选题（10题）：答对 <strong>${mxCorrect}/${mxTotal}</strong> 题<br><br>
                所有做错的题目已自动加入您的“错题本”，方便日后复习！
            `;
            
            openModal('modal-exam-result');
        }

        // Modal utility
        function openModal(id) {
            document.getElementById(id).style.display = 'flex';
        }

        function closeModal(id) {
            document.getElementById(id).style.display = 'none';
        }

        // Initialize on page load
        window.onload = () => {
            loadState();
            
            // Close dropdown when clicking outside
            document.addEventListener('click', function(event) {
                const wrapper = document.getElementById('random-settings-wrapper');
                const dropdown = document.getElementById('random-settings-dropdown');
                if (wrapper && dropdown && !wrapper.contains(event.target)) {
                    dropdown.style.display = 'none';
                }
            });
        };
    </script>
</body>
</html>
"""

    # Replace questions placeholder with actual JSON data
    # Format questions cleanly
    questions_json_str = json.dumps(questions, ensure_ascii=False, indent=4)
    html_content = html_template.replace("/* QUESTIONS_DATA */", questions_json_str)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    print(f"Compilation Successful!")
    print(f"Web application generated at: {output_path}")

if __name__ == "__main__":
    main()
