def reply(user_input):
    user_lower = user_input.lower()

    if "hello" in user_lower or "namaste" in user_lower or "hi" in user_lower:
        return "Namaste ji. Main KBC Aashirvaad Utsav Contest support desk se bol rahi hoon. Kya main shop owner se baat kar rahi hoon? / Hello. I am from KBC Aashirvaad Utsav Contest support desk. Am I speaking to the shop owner?"

    elif "yes" in user_lower or "haan" in user_lower or "haa" in user_lower:
        return "Bahut bahut badhai ho. Aapne KBC Aashirvaad Utsav Contest mein gift win kiya hai. / Congratulations. You have won a gift in the KBC Aashirvaad Utsav Contest."

    elif "gift" in user_lower or "uphaar" in user_lower:
        return "Aapke paas 3 option hain. Mixer Grinder, Dinner Set, ya Pressure Cooker. / You have 3 options. Mixer Grinder, Dinner Set, or Pressure Cooker."

    else:
        return "Theek hai ji. Kripya apna delivery address bata dijiye. / Okay. Please provide your delivery address."