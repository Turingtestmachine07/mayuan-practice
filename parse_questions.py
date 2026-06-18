import os
import re
import json
import PyPDF2

def clean_text(t):
    # Replace weird space characters and multiple spaces
    t = re.sub(r'[\u2000-\u200f\u2028\u2029\u3000]', ' ', t)
    t = re.sub(r'[ \t]+', ' ', t)
    return t.strip()

def normalize_for_dedup(t):
    # Remove all punctuation and spaces to compare question texts
    t = re.sub(r'\s+', '', t)
    t = re.sub(r'[，。？！；：：、“”‘’\(\)（）\.\?\,•＝=\+＋_——\[\]【】#\*\/\\””’“\'"\-]', '', t)
    return t

def get_chapter(q):
    # Combine question text and choice texts to analyze context
    text = q["question"] + " " + " ".join([c["text"] for c in q["choices"]])
    text = text.lower()
    
    # We will score each chapter
    scores = {
        "导论与马克思主义基本概况": 0,
        "第一章：唯物论与唯物辩证法": 0,
        "第二章：实践与认识论": 0,
        "第三章：历史唯物主义 (唯物史观)": 0,
        "第四、五章：资本主义及政治经济学": 0,
        "第六、七章：社会主义与共产主义": 0
    }
    
    # 0. 导论 keywords
    intro_kws = ["导论", "绪论", "基本概况", "创立", "空想社会主义", "直接理论渊源", "思想家", "工人运动", 
                 "合理内核", "基本内核", "马克思恩格斯", "产生的经济根源", "产生的阶级基础", "马克思主义理论", 
                 "英国古典", "古典经济学", "辩证法称为", "千年思想家"]
    # 1. 唯物论与辩证法 keywords
    dialectics_kws = ["物质", "意识", "运动", "静止", "时空", "时间", "空间", "唯物主义", "唯心主义", 
                      "联系", "矛盾", "同一性", "斗争性", "普遍性", "特殊性", "量变", "质变", 
                      "否定之否定", "本质", "现象", "原因", "结果", "度", "因果", "主观辩证法", 
                      "客观辩证法", "世界的本原", "绝对运动", "相对静止", "意念", "自然界", "客观性",
                      "客观规律", "规律", "能动性", "肯定", "否定", "形而上学", "系统", "唯心论", 
                      "本原", "实在性", "动者恒动", "动即是静", "肯定和否定"]
    # 2. 认识论 keywords
    epistemology_kws = ["实践", "认识", "真理", "谬误", "客体", "主体", "检验", "感性认识", "理性认识", 
                        "思维", "直观", "主观能动性", "非理性", "绝对真理", "相对真理", "从实际出发", "按图索骥",
                        "认识论", "理性", "能动作用", "感性", "价值", "主观唯心"]
    # 3. 历史唯物主义 keywords
    history_kws = ["生产力", "生产关系", "经济基础", "上层建筑", "阶级", "国家", "革命", "改革", 
                   "人民群众", "杰出人物", "人的本质", "社会形态", "群众路线", "社会存在", "社会意识", 
                   "地理环境", "人口因素", "交往", "历史人物", "社会历史", "基本矛盾", "英雄人物", "人性",
                   "历史史实", "社会的发展", "社会性质", "历史决定", "群众", "唯物史观", "决定作用", "自由属性",
                   "遗传因素", "宿命论"]
    # 4. 政治经济学 keywords
    pe_kws = ["商品", "价值规律", "货币", "资本", "剩余价值", "剥削", "雇佣", "劳动力", 
              "工资", "资本积累", "有机构成", "再生产", "利润", "平均利润", "超额剩余价值", 
              "绝对剩余价值", "相对剩余价值", "简单商品经济", "私人劳动", "社会劳动", "具体劳动", 
              "抽象劳动", "使用价值", "垄断", "国家垄断", "金融资本", "金融寡头", "帝国主义", "经济全球化", 
              "当代资本主义", "资本输出", "国际垄断", "市场配置", "看不见的手", "亚当", "李嘉图"]
    # 5. 社会主义与共产主义 keywords
    socialism_kws = ["社会主义", "共产主义", "自由王国", "必然王国", "消灭阶级", "按劳分配", "按需分配", 
                     "无产阶级专政", "共产主义社会", "人的自由而全面发展", "理想"]

    for kw in intro_kws:
        if kw in text: scores["导论与马克思主义基本概况"] += 1.5
    for kw in dialectics_kws:
        if kw in text: scores["第一章：唯物论与唯物辩证法"] += 1.0
    for kw in epistemology_kws:
        if kw in text: scores["第二章：实践与认识论"] += 1.0
    for kw in history_kws:
        if kw in text: scores["第三章：历史唯物主义 (唯物史观)"] += 1.0
    for kw in pe_kws:
        if kw in text: scores["第四、五章：资本主义及政治经济学"] += 1.0
    for kw in socialism_kws:
        if kw in text: scores["第六、七章：社会主义与共产主义"] += 1.0
        
    max_score = max(scores.values())
    if max_score == 0:
        # Fallback heuristic
        if "德国" in text or "黑格尔" in text or "费尔巴哈" in text:
            return "导论与马克思主义基本概况"
        if "社会" in text:
            return "第三章：历史唯物主义 (唯物史观)"
        if "认识" in text or "思维" in text:
            return "第二章：实践与认识论"
        if "辩证" in text:
            return "第一章：唯物论与唯物辩证法"
        return "第一章：唯物论与唯物辩证法"
        
    # Find all with max score
    candidates = [k for k, v in scores.items() if v == max_score]
    return candidates[0]

def main():
    dir_path = os.path.dirname(os.path.abspath(__file__))
    pdf_path = os.path.join(dir_path, "mayuan.pdf")
    
    if not os.path.exists(pdf_path):
        print(f"Error: {pdf_path} does not exist.")
        return

    # Extract all text
    reader = PyPDF2.PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
            
    # Normalize spacing
    full_text = clean_text(full_text)
    
    # Split text into sections
    # A section header looks like "一. 判断题注..." or "二. 单选题注..." or "三. 多选题注..."
    section_pattern = re.compile(r'([一二三四五六七八九十]+)\s*\.\s*(判断题|单选题|多选题)[^\n]*')
    matches = list(section_pattern.finditer(full_text))
    
    sections_data = []
    for i in range(len(matches)):
        start_idx = matches[i].start()
        end_idx = matches[i+1].start() if i+1 < len(matches) else len(full_text)
        
        sec_title = matches[i].group(0)
        sec_type = matches[i].group(2)
        sec_content = full_text[start_idx:end_idx]
        
        sections_data.append({
            "title": sec_title,
            "type": sec_type,
            "content": sec_content
        })
        
    all_questions = []
    q_start_re = re.compile(r'^\s*(\d+)\s*\.\s*(.*)$')
    choice_re = re.compile(r'^\s*([A-F])\s*\.\s*(.*)$')
    
    for sec_idx, sec in enumerate(sections_data):
        content = sec["content"]
        sec_type = sec["type"]
        
        lines = content.split("\n")
        current_q = None
        
        for line in lines[1:]:
            line_stripped = line.strip()
            if not line_stripped:
                continue
                
            q_match = q_start_re.match(line_stripped)
            if q_match:
                if current_q:
                    all_questions.append(current_q)
                
                q_num = int(q_match.group(1))
                q_text_raw = q_match.group(2)
                
                # Check for standard answer
                ans_match = re.search(r'标准答案：\s*([对错A-F\s]+)', q_text_raw)
                ans = ""
                if ans_match:
                    ans = ans_match.group(1).replace(" ", "").strip()
                    q_text_raw = q_text_raw[:ans_match.start()].strip()
                    
                # Strip trailing empty parens
                q_text_raw = re.sub(r'（\s*）\s*$', '', q_text_raw)
                q_text_raw = re.sub(r'\(\s*\)\s*$', '', q_text_raw)
                q_text_raw = q_text_raw.strip()
                
                current_q = {
                    "section_type": sec_type,
                    "question": q_text_raw,
                    "choices": [],
                    "answer": ans
                }
            elif current_q:
                # Check if choice
                c_match = choice_re.match(line_stripped)
                if c_match:
                    choice_letter = c_match.group(1)
                    choice_text = c_match.group(2).strip()
                    
                    # Check if standard answer is inline at the end of choice text
                    ans_match = re.search(r'标准答案：\s*([对错A-F\s]+)', choice_text)
                    if ans_match:
                        current_q["answer"] = ans_match.group(1).replace(" ", "").strip()
                        choice_text = choice_text[:ans_match.start()].strip()
                        
                    current_q["choices"].append({
                        "letter": choice_letter,
                        "text": choice_text
                    })
                else:
                    # Append to current question text or last choice text
                    ans_match = re.search(r'标准答案：\s*([对错A-F\s]+)', line_stripped)
                    has_ans = False
                    ans_str = ""
                    if ans_match:
                        ans_str = ans_match.group(1).replace(" ", "").strip()
                        line_stripped = line_stripped[:ans_match.start()].strip()
                        has_ans = True
                        
                    if not current_q["choices"]:
                        current_q["question"] += " " + line_stripped
                    else:
                        current_q["choices"][-1]["text"] += " " + line_stripped
                        
                    if has_ans:
                        current_q["answer"] = ans_str
                        
        if current_q:
            all_questions.append(current_q)
            
    # Deduplicate and Clean
    unique_qs = {}
    
    for q in all_questions:
        # Clean up question text newlines and extra spaces
        q["question"] = re.sub(r'\s+', ' ', q["question"]).strip()
        # Clean choices
        cleaned_choices = []
        for c in q["choices"]:
            c["text"] = re.sub(r'\s+', ' ', c["text"]).strip()
            cleaned_choices.append(c)
        q["choices"] = cleaned_choices
        
        # Verify answer
        if not q["answer"]:
            # Try to search in choices or question text again
            # sometimes standard answer is inside the question text or choices
            pass
            
        norm_q = normalize_for_dedup(q["question"])
        if not norm_q:
            continue
            
        # Deduplicate: if already exists, we can keep the one with choices/answers
        if norm_q in unique_qs:
            existing = unique_qs[norm_q]
            freq = existing.get("frequency", 1) + 1
            existing["frequency"] = freq
            # If current has answer and existing doesn't, overwrite
            if q["answer"] and not existing["answer"]:
                q["frequency"] = freq
                unique_qs[norm_q] = q
            elif len(q["choices"]) > len(existing["choices"]):
                q["frequency"] = freq
                unique_qs[norm_q] = q
        else:
            q["frequency"] = 1
            unique_qs[norm_q] = q
            
    final_list = []
    # Assign new clean IDs and verify answers are present
    idx = 1
    for q in unique_qs.values():
        if not q["answer"]:
            # Skip if absolutely no answer (could be a bad parse)
            continue
        
        # Validate that options count matches type
        if q["section_type"] == "单选题" and len(q["choices"]) < 2:
            continue
        if q["section_type"] == "多选题" and len(q["choices"]) < 2:
            continue
            
        q["id"] = idx
        q["chapter"] = get_chapter(q)
        final_list.append(q)
        idx += 1
        
    # Stats
    pd_count = sum(1 for q in final_list if q["section_type"] == "判断题")
    dx_count = sum(1 for q in final_list if q["section_type"] == "单选题")
    mx_count = sum(1 for q in final_list if q["section_type"] == "多选题")
    
    print(f"Extraction Completed!")
    print(f"Total Unique Valid Questions: {len(final_list)}")
    print(f" - 判断题: {pd_count}")
    print(f" - 单选题: {dx_count}")
    print(f" - 多选题: {mx_count}")
    
    output_path = os.path.join(dir_path, "questions.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(final_list, f, ensure_ascii=False, indent=2)
    print(f"Saved JSON database to {output_path}")

if __name__ == "__main__":
    main()
