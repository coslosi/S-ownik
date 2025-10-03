meme_dict = {
            "CRINGE": "Coś wyjątkowo dziwnego lub zawstydzającego",
            "LOL": "Częsta reakcja na coś zabawnego",
            "BRAINROT": "pejoratywne określenie treści kulturowych i stylu komunikacyjnego, tworzonych przez młodych użytkowników TikToka, którzy należą głównie do pokolenia Alfa i są nieustannie „podłączeni” do mediów społecznościowych. Słowo wywodzi się z języka angielskiego, gdzie oznacza 'gnicie mózgu’ i nazywa praktykę tworzenia i pochłanianie treści wyłącznie rozrywkowych, wiralowych, memicznych, niemających określonego znaczenia i celu",
            }

for i in range(5):
    word = input("Wpisz słowo, którego nie rozumiesz (używaj wielkich liter!): ")
    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("Nie znaleziono takiego słowa w słowniku")
        break
