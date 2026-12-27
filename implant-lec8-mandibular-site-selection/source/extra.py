"""Extra MCQs (from the lecture text only) used by the reference layout; the first option is the correct one."""
import os
def Q(en, ar, *o): return dict(en=en, ar=ar, options=[list(x) for x in o])

extra = [
 Q("The anterior mandibular bone with the greatest height is located between the:", "عظم الفك السفلي الأمامي ذو الارتفاع الأكبر يقع بين:",
   ("mental foramina", "الثقبتين الذقنيتين"), ("maxillary sinuses", "الجيبين الفكيين"), ("mandibular condyles", "اللقمتين الفكيتين"), ("third molars", "الأرحاء الثالثة")),
 Q("The most common type of mandibular arch form is the:", "أكثر أشكال القوس السفلية شيوعًا هو الشكل:",
   ("ovoid", "البيضوي"), ("square", "المربع"), ("tapering", "المستدق"), ("curved bar", "القضيب المنحني")),
 Q("In OD-1, the problem associated with the existing denture relates primarily to:", "في `OD-1` تتعلق مشكلة الطقم الحالي أساسًا بـ:",
   ("the amount of retention", "مقدار التثبيت"), ("the color of the teeth", "لون الأسنان"), ("the speech", "النطق"), ("the bite force", "قوة العض")),
 Q("The posterior ridge form with high parallel walls gives good to excellent conditions for:", "يعطي شكل الارتفاع السنخي الخلفي ذو الجدران العالية المتوازية ظروفًا جيدة إلى ممتازة لـ:",
   ("conventional denture support and stability", "إسناد الطقم التقليدي وثباته"), ("a distal cantilever", "كابول وحشي"), ("screw loosening", "ارتخاء البراغي"), ("bone loss", "فقدان العظم")),
 Q("When B and D implants are used in OD-1, the prosthesis may act during anterior biting forces as a:", "عند استخدام زرعتي `B` و`D` في `OD-1` قد يعمل التعويض أثناء قوى العض الأمامية بوصفه:",
   ("splint for the two implants", "جبيرة للزرعتين"), ("cantilever for the two implants", "كابولًا للزرعتين"), ("superstructure bar", "قضيب بنية علوية"), ("third implant", "زرعة ثالثة")),
 Q("Poor implant support and stability in OD-1 is because of the:", "ضعف إسناد الزرعات وثباتها في `OD-1` سببه:",
   ("independent nature of the implants", "الطبيعة المستقلة للزرعات"), ("long connecting bar", "القضيب الرابط الطويل"), ("distal cantilever", "الكابول الوحشي"), ("three coping screws", "البراغي الثلاثة")),
 Q("Another disadvantage of OD-1 is an increase in:", "من العيوب الأخرى لـ `OD-1` زيادة:",
   ("prosthetic maintenance appointments", "مواعيد صيانة التعويض"), ("the number of implants needed at surgery", "عدد الزرعات اللازمة في الجراحة"), ("the superstructure flexure", "انثناء البنية العلوية"), ("the implant surface area", "مساحة سطح الزرعات")),
 Q("Connecting the four A, B, D and E implants with a bar corresponds to option:", "ربط الزرعات الأربع `A` و`B` و`D` و`E` بقضيب يقابل الخيار:",
   ("OD-4", "`OD-4`"), ("OD-1", "`OD-1`"), ("OD-2", "`OD-2`"), ("OD-3", "`OD-3`")),
 Q("The bar with four implants may be cantilevered to help reduce the:", "قد يُمدّ قضيب الزرعات الأربع كابولًا للمساعدة في تقليل:",
   ("posterior bone loss", "فقدان العظم الخلفي"), ("anterior esthetics", "الجمالية الأمامية"), ("number of attachments", "عدد الوصلات"), ("available bone height", "ارتفاع العظم المتوفر")),
 Q("Compared with individual implants, splinting two anterior implants with a bar results in:", "مقارنةً بالزرعات المنفردة، يؤدي ربط زرعتين أماميتين بقضيب إلى:",
   ("reduced loading forces", "تقليل قوى التحميل"), ("increased loading forces", "زيادة قوى التحميل"), ("no change in the loading forces", "عدم تغيّر قوى التحميل"), ("loss of retention", "فقدان التثبيت")),
 Q("Which attachments allow movement of the prosthesis and can be added to the OD-2 bar?", "أي الوصلات تسمح بحركة التعويض ويمكن إضافتها إلى قضيب `OD-2`؟",
   ("O-ring or Hader clip", "`O-ring` أو `Hader clip`"), ("Coping screws", "براغي `coping`"), ("Cover screws", "براغي التغطية"), ("Distal cantilevers", "الكابولات الوحشية")),
 Q("In FIGURE 23-31, the implant overdenture that does not allow prosthesis movement is:", "في الشكل `23-31`، الطقم الفوقي الذي لا يسمح بحركة التعويض هو:",
   ("PM-0", "`PM-0`"), ("PM-3", "`PM-3`"), ("PM-2", "`PM-2`"), ("PM-6", "`PM-6`")),
 Q("The RP-5 prosthesis rotates during function on the anterior implants, so it may load the:", "يدور التعويض `RP-5` أثناء الوظيفة على الزرعات الأمامية، لذلك قد يحمّل:",
   ("soft tissues of the posterior mandible", "الأنسجة الرخوة للفك السفلي الخلفي"), ("maxillary sinus", "الجيب الفكي"), ("mental foramina", "الثقبتين الذقنيتين"), ("opposing implants", "الزرعات المقابلة")),
 Q("The two independent implants of option 1 are best inserted in B and D to limit the:", "يُفضّل إدخال زرعتي الخيار الأول المستقلتين في `B` و`D` للحد من:",
   ("forward rocking of the restoration during function", "تأرجح التعويض إلى الأمام أثناء الوظيفة"), ("height of the attachments", "ارتفاع الوصلات"), ("cost of the prosthesis", "كلفة التعويض"), ("lingual flange extension", "امتداد الجناح اللساني")),
 Q("Implants in the A and E positions are placed just anterior to the:", "توضع زرعات الموضعين `A` و`E` أمام:",
   ("mental foramina", "الثقبتين الذقنيتين"), ("maxillary tuberosity", "الحدبة الفكية"), ("incisive canal", "القناة القاطعة"), ("retromolar pad", "الوسادة خلف الرحوية")),
 Q("Joining A and E implants with a straight bar places the bar:", "ربط زرعتي `A` و`E` بقضيب مستقيم يجعل القضيب:",
   ("lingual to the ridge", "لسانيًا بالنسبة إلى الارتفاع السنخي"), ("buccal to the ridge", "دهليزيًا بالنسبة إلى الارتفاع السنخي"), ("below the ridge", "تحت الارتفاع السنخي"), ("distal to the mental foramina", "وحشي الثقبتين الذقنيتين")),
 Q("Which is a disadvantage of joining A and E implants with a straight bar?", "أي مما يأتي من عيوب ربط زرعتي `A` و`E` بقضيب مستقيم؟",
   ("Difficulty with speech", "صعوبة النطق"), ("Decreased bar flexure", "نقص انثناء القضيب"), ("Lower bite force", "قوة عض أقل"), ("Smaller lateral load", "حمل جانبي أقل")),
 Q("In OD-3 the superstructure bar connects the implants with:", "في `OD-3` يربط قضيب البنية العلوية الزرعات:",
   ("no distal cantilever", "من دون كابول وحشي"), ("a long distal cantilever", "مع كابول وحشي طويل"), ("two distal cantilevers", "مع كابولين وحشيين"), ("an anterior cantilever only", "مع كابول أمامي فقط")),
 Q("The posterior ridge form determines the extension of the denture’s:", "يحدّد شكل الارتفاع السنخي الخلفي امتداد:",
   ("posterior lingual flange", "الجناح اللساني الخلفي للطقم"), ("anterior labial flange", "الجناح الشفوي الأمامي للطقم"), ("superstructure bar", "قضيب البنية العلوية"), ("attachment height", "ارتفاع الوصلة")),
 Q("If a patient with poor posterior ridge form requires more stability, the number of implants indicated is:", "إذا احتاج مريض ذو شكل ضعيف للارتفاع السنخي الخلفي إلى ثبات أكثر، فعدد الزرعات المستطب هو:",
   ("more than three", "أكثر من ثلاث"), ("one", "واحدة"), ("two", "اثنتان"), ("three", "ثلاث")),
]

def tweak(blocks):
    """BOX 23-6: the two bold lines are the headings of their own points."""
    out = []
    small = {"od3.jpg": "42mm", "od3bd.jpg": "26mm", "od3d.jpg": "28mm"}      # keep the last picture on its page
    for b in blocks:
        if b["t"] == "figure" and os.path.basename(b["src"]) in small:
            b = dict(b, h=small[os.path.basename(b["src"])])
        if b["t"] == "card" and len(b["en"]) == 11 and "straight bar" in b["en"][0]:
            e, a = b["en"], b["ar"]
            for h, i, j in ((0, 1, 4), (4, 5, 9)):
                out.append(dict(t="card", en=[], ar=[], list_en=e[i:j], list_ar=a[i:j], head_en=e[h], head_ar=a[h]))
            out.append(dict(t="card", en=e[9:], ar=a[9:]))
        else:
            out.append(b)
    return out
