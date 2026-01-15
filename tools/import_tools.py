import os
import sys
import re
import json
from llama_parse import LlamaParse

# --- PATH SETUP ---
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from core.database import SessionLocal, Question

def clean_text(t):
    return " ".join(t.split())

def import_exam_ai_way(pdf_path, subject_name, raw_answer_key):
    # 1. Initialize LlamaParse
    # Replace with your actual API key
    parser = LlamaParse(
        api_key="llx-7rzHHzT4ZkMQ3nObHEGDUmyVEWKTpFm2pyyVCL7O3KoIDasL", 
        result_type="markdown", 
        num_workers=4,
        verbose=True
    )

    print(f"🧠 AI is analyzing {pdf_path}. This will take a moment...")
    documents = parser.load_data(pdf_path)
    full_text = "\n".join([doc.text for doc in documents])

    # 2. Setup the Regex for Markdown structure
    # AI usually cleans the text into a format like:
    # 1. Question text here...
    # 1. Option A
    # 2. Option B...
    q_pattern = r"(?:^|\n)(\d+)\s+(.*?)\s+1\.(.*?)\s+2\.(.*?)\s+3\.(.*?)\s+4\.(.*?)(?=\n\d+\s+|$)"
    matches = re.findall(q_pattern, full_text, re.DOTALL)
    
    # 3. Prepare Answer Map (for your '1. (2)' format)
    answer_map = {}
    key_pattern = r"(\d+)\.\s+\(([1-4])\)"
    key_matches = re.findall(key_pattern, raw_answer_key)
    for q_id, ans in key_matches:
        answer_map[int(q_id)] = ans

    # 4. Save to Database
    db = SessionLocal()
    count = 0
    for m in matches:
        q_id = int(m[0])
        # Only process valid question IDs
        if q_id > 200: continue 

        options = [clean_text(opt) for opt in m[2:6]]
        
        new_q = Question(
            id=q_id,
            text=clean_text(m[1]),
            subject=subject_name,
            options_json=json.dumps(options),
            correct_option=answer_map.get(q_id, "PENDING"),
            difficulty="AI-Parsed"
        )
        db.merge(new_q)
        count += 1

    db.commit()
    db.close()
    print(f"🚀 AI SUCCESS: Loaded {count} questions for {subject_name}!")

if __name__ == "__main__":
    pdf_file = r"C:\Users\VANSHIKA COMPUTERS\Desktop\The_Lattice\waves_neet.pdf"
    
    # Your Physics Waves key
    ans_key = """
    1. (2) 2. (4) 3. (3) 4. (2) 5. (4)
6. (1) 7. (4) 8. (2) 9. (4) 10. (3)
11. (3) 12. (2) 13. (1) 14. (1) 15. (4)
16. (1) 17. (2) 18. (2) 19. (4) 20. (4)
21. (1) 22. (4) 23. (3) 24. (4) 25. (1)
26. (4) 27. (2) 28. (1) 29. (2) 30. (4)
31. (3) 32. (3) 33. (1) 34. (1) 35. (4)
36. (2) 37. (4) 38. (3) 39. (2) 40. (4)
41. (2) 42. (3) 43. (4) 44. (1) 45. (4)
46. (4) 47. (2) 48. (4) 49. (3) 50. (1)
51. (3) 52. (3) 53. (1) 54. (4) 55. (4)
56. (3) 57. (1) 58. (1) 59. (2) 60. (2)
61. (1) 62. (2) 63. (1) 64. (1) 65. (1)
66. (3) 67. (4) 68. (2) 69. (3) 70. (2)
71. (3) 72. (2) 73. (4) 74. (2) 75. (1)
76. (4) 77. (4) 78. (4) 79. (2) 80. (4)
81. (3) 82. (3) 83. (3) 84. (2) 85. (1)
86. (3) 87. (2) 88. (4) 89. (3) 90. (4)
91. (1) 92. (4) 93. (3) 94. (3) 95. (2)
96. (1) 97. (1) 98. (4) 99. (4) 100. (2)
101. (1) 102. (4) 103. (2) 104. (3) 105. (4)
106. (2) 107. (3) 108. (2) 109. (3) 110. (1)
111. (4) 112. (3)
    """

    import_exam_ai_way(pdf_file, "Physics_Waves", ans_key)