from django.shortcuts import render

ALLOWED_NAMES = [
    "matsu", "jan matsu", "mathew", "jan mathew",
    "matsu landicho", "matsu g. landicho", "matsu g landicho",
    "jan matsu landicho", "jan matsu g. landicho", "jan matsu g landicho",
    "jan mathew landicho", "jan mathew g. landicho", "jan mathew g landicho",
]

FIRST_MSG_DATES = ["august 14, 2024", "august 14 2024", "aug 14, 2024", "aug 14 2024", "08/14/2024", "8/14/2024", "2024-08-14"]
CONTINUOUS_DATES = ["august 19, 2024", "august 19 2024", "aug 19, 2024", "aug 19 2024", "08/19/2024", "8/19/2024", "2024-08-19"]
FIRST_DATE_ANSWERS = ["october 1, 2024", "october 1 2024", "oct 1, 2024", "oct 1 2024", "10/01/2024", "10/1/2024", "2024-10-01"]

def home(request):
    step = "login"
    error = None
    entered_name = request.POST.get("user_name", "").strip().lower()

    if request.method == "POST":
        current_step = request.POST.get("step")

        # Step 1: Authentication
        if current_step == "login":
            if entered_name in ALLOWED_NAMES:
                step = "question_1"
            else:
                error = "Access denied. Name not recognized."
                step = "login"

        # Step 2: Clicked NO
        elif current_step == "clicked_no":
            step = "forced_yes"

        # Step 3: Clicked YES -> Ask 1st Message Date
        elif current_step in ["clicked_yes", "clicked_forced_yes"]:
            step = "question_first_msg"

        # Step 4: Validate 1st Message Date -> Ask Continuous Date
        elif current_step == "submit_first_msg":
            first_msg_answer = request.POST.get("first_msg_date", "").strip().lower()
            if first_msg_answer in FIRST_MSG_DATES:
                step = "question_continuous"
            else:
                error = "hala bat di mo alam, ano yonnnnn"
                step = "question_first_msg"

        # Step 5: Validate Continuous Date -> Ask Reason (Taal)
        elif current_step == "submit_continuous":
            continuous_answer = request.POST.get("continuous_date", "").strip().lower()
            if continuous_answer in CONTINUOUS_DATES:
                step = "question_reason"
            else:
                error = "hala bat di mo alam, ano yonnnnn"
                step = "question_continuous"

        # Step 6: Validate Reason Contains 'taal' -> Ask First Date
        elif current_step == "submit_reason":
            reason_answer = request.POST.get("reason_text", "").strip().lower()
            if "taal" in reason_answer:
                step = "question_first_date"
            else:
                error = "hala bat di mo alam, ano yonnnnn"
                step = "question_reason"

        # Step 7: Validate First Date -> Ask Location
        elif current_step == "submit_first_date":
            user_input = request.POST.get("first_date", "").strip().lower()
            if user_input in FIRST_DATE_ANSWERS:
                step = "question_date_location"
            else:
                error = "hala bat di mo alam, ano yonnnnn"
                step = "question_first_date"

        # Step 8: Validate Location -> Intermission
        elif current_step == "submit_date_location":
            user_input = request.POST.get("date_location", "").strip().lower()
            if "sm" in user_input:
                step = "intermission"
            else:
                error = "hala bat di mo alam, ano yonnnnn"
                step = "question_date_location"

        # Step 9: Proceed -> Congratulations Message
        elif current_step == "submit_intermission":
            step = "congratulations"
            
        # Step 10: Open Box -> Success
        elif current_step == "submit_congratulations":
            step = "success"

    return render(request, "matsu/name.html", {
        "step": step,
        "error": error,
        "entered_name": entered_name,
    })