import json

def compress_file(input_file, compressed_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    import re
    tokens = re.findall(r'\S+|\n|\s+', content)
    
    unique_words = []
    word_to_idx = {}
    for word in tokens:
        if word not in word_to_idx:
            word_to_idx[word] = len(unique_words)
            unique_words.append(word)
            
    compressed_data = [word_to_idx[word] for word in tokens]
    
    data_to_save = {
        "dictionary": unique_words,
        "indices": compressed_data
    }
    
    with open(compressed_file, 'w', encoding='utf-8') as f:
        json.dump(data_to_save, f, ensure_ascii=False)
    
    print(f"Đã nén xong vào file: {compressed_file}")

def decompress_file(compressed_file, output_file):
    with open(compressed_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    dictionary = data["dictionary"]
    indices = data["indices"]
    
    original_content = "".join([dictionary[idx] for idx in indices])
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(original_content)
        
    print(f"Đã giải nén và khôi phục vào file: {output_file}")

original_txt = "fileName.txt"
with open(original_txt, "w", encoding="utf-8") as f:
    f.write("Thuyền và biển\nChỉ có thuyền mới hiểu\nBiển mênh mông nhường nào\nChỉ có biển mới biết\nThuyền đi đâu về đâu")

compress_file(original_txt, "compressed_data.json")

decompress_file("compressed_data.json", "restored_file.txt")