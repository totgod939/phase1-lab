PASS_LINE = 60
names = ["学生1", "学生2", "学生3", "学生4", "学生5",
         "学生6", "学生7", "学生8", "学生9", "学生10"]
scores = [95, 82, 76, 64, 58, 89, 91, 73, 47, 85]

def average(scores):
    return sum(scores)/len(scores)

def pass_rate(scores,line=PASS_LINE):
    passed = 0
    for s in scores:
        if s>=line:
            passed += 1
    return passed/len(scores)*100

def print_table(names,scross):
    print("学生\t成绩\t结果")
    for i in range(len(scores)):
        s = scores[i]
        result = "及格" if s >= PASS_LINE else "不及格"
        print(f"{names[i]}\t{s}\t{result}")



def distribution(scores):
    counts = {"90+": 0, "80-89": 0, "70-79": 0, "60-69": 0, "<60": 0}
    for s in scores:
        if s >= 90:
            counts["90+"] += 1
        elif s >= 80:
            counts["80-89"] += 1
        elif s >= 70:
            counts["70-79"] += 1
        elif s >= 60:
            counts["60-69"] += 1
        else:
            counts["<60"] += 1
    for band, c in counts.items():
        print(f"{band}: {c} 人")



def print_summary(scores):
    print("成绩统计+分数段")
    print(f"人数:{len(scores)}")
    print(f"平均:{average(scores):.1f}")
    print(f"最高:{max(scores)} 最低{min(scores)}")
    print(f"及格率:{pass_rate(scores,PASS_LINE):.1f}%")

if __name__=="__main__":
    print_table(names,scores)
    print_summary(scores)
    distribution(scores)
