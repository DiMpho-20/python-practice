import json
def merge_files(file1,file2):
    with open(file1,"r") as f1:
        data1 = json.load(f1)

    with open(file2,"r") as f2:
        data2=json.load(f2)

    merged_list = data1+data2
    with open("merged.json", "w") as f:
        json.dump(merged_list, f, indent=2)

merge_files("files.json","file2.json")
print("Merged successfully")