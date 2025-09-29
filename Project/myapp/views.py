from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .models import SportsCategory,Sport,Quiz,Level, Scoreboard
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
# views.py
from django.shortcuts import render

def home(request):
    sports_data = [
        {
            "image": f"images/sport{i}.jpg",
            "title": title,
            "description": description,
        }
    for i, (title, description) in enumerate([
    ("🏏 Cricket (Outdoor Sport)", 
     "Cricket is more than just a game — it’s a global phenomenon that combines precision, patience, and explosive action. Played between two teams of eleven on a large oval field, the sport revolves around the captivating duel between bat and ball. Strategy meets skill with every delivery, every stroke, and every field placement.\n\n"
     "The game features three primary formats:\n\n"
     "-> Test cricket – the longest format, spanning up to five days, demanding mental resilience and strategic depth\n"
     "-> One Day Internationals (ODIs) – limited to 50 overs per side, balancing caution and aggression\n"
     "-> T20 cricket – the shortest and most dynamic version, delivering fast-paced thrills in just 20 overs a side\n\n"
     "Cricket is especially beloved in nations like India, England, Australia, Pakistan, and South Africa, with major tournaments like the ICC World Cup and the Indian Premier League (IPL) drawing massive global audiences.\n\n"
     "From a perfectly timed cover drive to a game-changing yorker or a stunning diving catch, cricket delivers moments of brilliance that stay etched in memory. It’s a sport steeped in tradition but constantly evolving — where passion, pressure, and performance collide.\n\n"
     "Think you’ve mastered the basics of this iconic sport? Step onto the pitch and take the quiz to prove your cricket smarts!"),


    ("⚽ Football (Outdoor Sport)",
     "Football, also known as soccer in some countries, is the world’s most popular team sport, uniting people across cultures with its universal appeal. Played between two teams of eleven players on a rectangular field, the game is all about scoring goals by getting the ball past the opposing goalkeeper.\n\n"
     "The sport is fast-paced, demanding speed, coordination, stamina, and sharp decision-making. Every pass, dribble, and goal is a mix of creativity and skill. Matches are typically 90 minutes long, split into two halves, and the side with the most goals wins.\n\n"
     "From local schoolgrounds to grand stadiums like Camp Nou and Wembley, football ignites passion. Iconic tournaments such as the FIFA World Cup, UEFA Champions League, and Copa América bring billions of fans together in celebration of the game. Football is more than just a sport — it's a way of life in many countries, producing legends like Pelé, Diego Maradona, Lionel Messi, and Cristiano Ronaldo.\n\n"
     "Do you think you're a football fanatic? Let’s find out — take the quiz and test your football IQ!"),

    ("🏑 Hockey (Outdoor Sport)",
     "Hockey is a fast-paced and dynamic team sport played on a rectangular field with curved sticks and a small, hard ball. Each team has eleven players who use their sticks to dribble, pass, and strike the ball into the opponent’s goal. Precision, coordination, and relentless energy are at the core of this game.\n\n"
     "A standard match is divided into four quarters, and it’s during these intense segments that tactics unfold — from clever passes to bold interceptions and powerful shots on goal. Unlike many sports, the stick-handling in hockey demands incredible lower-body strength and upper-body finesse.\n\n"
     "Field hockey thrives in countries like India, the Netherlands, Australia, and Germany, and features both men's and women's competitions at international levels, including the Olympics.\n\n"
     "With strategies constantly shifting, and momentum swinging in seconds, hockey keeps spectators on the edge of their seats. The sound of the ball hitting the backboard is nothing short of electric.\n\n"
     "How well do you understand this action-packed sport? Slide into the quiz and test your hockey smarts!"),

    ("🏃 Athletics (Outdoor Sport)",
     "Athletics is the purest expression of human movement — encompassing running, jumping, and throwing events that push the limits of speed, strength, and stamina. From sprinting on the track to soaring through the air in pole vault, athletics showcases raw physical power and technical precision.\n\n"
     "The sport is divided into:\n\n"
     "- Track events (like sprints, middle-distance, and long-distance races)\n"
     "- Field events (such as high jump, long jump, shot put, and javelin throw)\n"
     "- Combined events like the decathlon.\n\n"
     "Athletics is a cornerstone of the Olympic Games and a symbol of individual achievement, where even milliseconds and centimeters can define legends.\n\n"
     "Every event demands specific training, discipline, and focus. Whether it's breaking through the tape at the finish line or sticking the perfect landing in a sandpit, each moment in athletics is a triumph of effort and willpower.\n\n"
     "Think you've got the basics down? Race into the quiz and show how far your athletics knowledge can go!"),

    ("♟️ Chess (Indoor Sport)",
     "Chess is an age-old strategy game played on a 64-square board between two players, each commanding 16 pieces. Although it lacks physical movement, it is one of the most mentally demanding sports in the world.\n\n"
     "Each piece — pawns, knights, bishops, rooks, the queen, and the king — moves in unique ways. The goal: checkmate your opponent’s king through strategic positioning and foresight.\n\n"
     "Chess is a battle of wits, where every move matters and anticipation of your opponent’s strategy is key. From opening theory to middle-game tactics and endgame precision, mastery comes with time and experience.\n\n"
     "International tournaments and global chess federations have elevated the game, making it both a recreational and competitive pursuit. It is also an official Olympic-recognized sport under the International Olympic Committee.\n\n"
     "Are you ready to make your move? Enter the chess quiz and prove your tactical brilliance!"),

    ("🏸 Badminton (Indoor Sport)",
     "Badminton is a lightning-fast racquet sport played indoors, where agility, reflexes, and shot precision take center stage. The game is played either as singles (1v1) or doubles (2v2), with players hitting a shuttlecock over a net using lightweight racquets.\n\n"
     "Matches are typically played as best-of-three games to 21 points. Rallies can be rapid-fire exchanges, with smashes, drop shots, and clears all part of the strategy. The shuttlecock’s unique flight makes timing and control essential.\n\n"
     "Badminton is especially popular across Asia and Europe and features prominently in the Olympic Games and other international competitions.\n\n"
     "The sport is a blend of explosive power and delicate finesse, where footwork and positioning are just as important as the swing itself.\n\n"
     "Feeling confident about your badminton basics? Smash your way into the quiz and test your knowledge!"),

    ("🏓 Table Tennis (Indoor Sport)",
     "Table Tennis, also known as ping pong, is a high-speed indoor sport played on a compact table with a lightweight ball and paddles. It’s a game of lightning reflexes, razor-sharp spins, and strategic placement.\n\n"
     "Played in singles or doubles formats, matches involve players serving, rallying, and aiming to win points by landing the ball on the opponent's side. Despite its simple setup, mastering the game takes years of practice and understanding of spin, angles, and timing.\n\n"
     "It's an Olympic sport that commands huge popularity in Asia and Europe, with professional leagues and global tournaments drawing passionate fans.\n\n"
     "With rallies often lasting just seconds, table tennis is a test of precision and mental alertness at every level.\n\n"
     "Think you can handle the speed? Paddle your way into the quiz and prove your ping pong prowess!"),

    ("🏀 Basketball (Indoor/Outdoor Sport)",
     "Basketball is an electrifying, high-intensity sport played between two teams of five players each, where the objective is to score points by shooting a ball through the opponent’s hoop. It’s a game of agility, speed, and strategy — combining teamwork and individual flair.\n\n"
     "The game is played on a rectangular court, with a hoop at each end. Players must dribble the ball while attempting to avoid the defense and score by shooting from various spots on the court. The fast breaks, alley-oops, three-pointers, and slam dunks are some of the many thrills that make basketball a fan favorite.\n\n"
     "The sport is particularly popular in the United States, where it is a cultural phenomenon, but it has a huge global following, with countries like Spain, Argentina, and China also making waves in international competitions. It is one of the top sports in the Summer Olympics.\n\n"
     "Basketball combines strength, agility, and mental acuity, as every second counts and every possession can lead to game-changing moments.\n\n"
     "Ready to take your shot? Jump into the quiz and show off your basketball IQ!"),

    ("🤼 Kabaddi (Outdoor Sport)",
     "Kabaddi is a fast-paced, contact sport with ancient roots, particularly popular in South Asia. It’s a team-based game where two teams take turns sending a \"raider\" into the opponent’s half of the field while chanting \"kabaddi, kabaddi\" in one breath.\n\n"
     "The raider attempts to tag opponents while avoiding being tackled, all while holding their breath. If the raider is tagged or fails to return to their side without taking a breath, the opposition scores points. Kabaddi is a game of strength, agility, and strategy, with each team constantly attempting to outmaneuver the other.\n\n"
     "This sport has a massive following in countries like India, Pakistan, and Bangladesh and is featured in the Asian Games. The Pro Kabaddi League has taken the sport to new heights, capturing the attention of a global audience.\n\n"
     "Kabaddi demands incredible stamina, teamwork, and the ability to think on your feet — literally!\n\n"
     "Think you can outwit and outlast your opponent? Jump into the kabaddi quiz and prove your skills!"),

    ("⛳ Golf (Outdoor Sport)",
     "Golf is a precision sport that combines technique, strategy, and mental focus. Played on expansive, meticulously designed courses, the goal is to hit a small ball into a series of holes using as few strokes as possible. Each hole presents unique challenges — from long fairways to tricky greens.\n\n"
     "The game is played individually, with players using a variety of clubs to navigate the course. With its emphasis on accuracy and consistency, golf requires incredible focus, patience, and a calm demeanor.\n\n"
     "Golf has a rich history and is played by millions worldwide, with iconic tournaments such as The Masters and the PGA Championship attracting global attention. It’s a central sport in the Summer Olympics as well, featuring both men's and women's competitions.\n\n"
     "Whether it's the strategy of selecting the right club or the thrill of a perfect putt, golf is a game that continues to captivate players and fans alike.\n\n"
     "Think you're ready to master the course? Tee off into the quiz and showcase your golf knowledge!")
], start=1)

    ]
    return render(request, 'my_app/home.html', {'sports_data': sports_data})

def about(request):
    return render(request, 'my_app/about.html')  # Create about.html


def sportscategory(request):
    categories = SportsCategory.objects.all()
    show_toast = request.session.pop('show_toast', False)  # Show only once
    return render(request, 'my_app/sportscategory.html', {
        'categories': categories,
        'show_toast': show_toast
    })


def sports_list(request, category):
    category = category.split()[0]  # Get only the first word ("Indoor" from "Indoor Sports")
    sports = Sport.objects.filter(category=category)
    return render(request, 'my_app/sports_list.html', {'category': category, 'sports': sports})

def levels_page(request, sport_id):
    sport = get_object_or_404(Sport, pk=sport_id)
    levels = Level.objects.filter(sport=sport)
    category = sport.category  # Assuming `sport.category` stores "Indoor" or "Outdoor"
    return render(request, 'my_app/levels_page.html', {
        'sport': sport,
        'levels': levels,
        'category': category
    })



def quiz_page(request, sport_id, level_id):
    sport = get_object_or_404(Sport, id=sport_id)
    level = get_object_or_404(Level, id=level_id)
    questions = Quiz.objects.filter(sport=sport, level=level)
    # Save start time in session for speed calculation
    request.session['quiz_start_time'] = now().timestamp()
    request.session['result_displayed'] = False
    request.session['quiz_result_context'] = None    
    return render(request, 'my_app/quiz_page.html', {'sport': sport, 'level': level, 'questions': questions})

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User

def user_login(request):
    # 🚫 If already logged in, skip login page
    if request.user.is_authenticated:
        return redirect('sportscategory')

    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        try:
            # 🔍 Get user by email
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
            
            if user is not None:
                login(request, user)
                request.session['show_toast'] = True  # ✅ Set toast flag
                return redirect('sportscategory')
            else:
                messages.error(request, "Invalid email or password.")
        except User.DoesNotExist:
            messages.error(request, "Invalid email or password.")

    return render(request, 'my_app/login.html')


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login

def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']  # ✅ new line for confirm password

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            user.save()
            messages.success(request, "Signup successful! Please log in.")
            return redirect('login')

    return render(request, 'my_app/signup.html')


from django.contrib.auth import logout

def user_logout(request):
    logout(request)
    return redirect('login')

from .models import SportFact, Sport, Level  # Import necessary models

def sport_facts_view(request, sport_id, level_id):
    # Get the Sport object by sport_id
    sport = Sport.objects.get(id=sport_id)

    # Get the Level object by level_id
    level = Level.objects.get(id=level_id)

    # Filter facts by both sport and level
    facts = SportFact.objects.filter(sport=sport, level=level)[:4]  # Only 3 facts for the specific sport and level
    
    # Pass the facts, sport, and level to the template
    return render(request, 'my_app/facts_page.html', {'facts': facts, 'sport': sport, 'level': level})

def quiz_result(request, sport_id, level_id):
    sport = get_object_or_404(Sport, id=sport_id)
    level = get_object_or_404(Level, id=level_id)

    if request.method == "POST":
        questions = Quiz.objects.filter(sport=sport, level=level)
        total_questions = questions.count()
        correct_answers = 0
        results = []

        start_time = request.session.get('quiz_start_time', now().timestamp())
        time_taken = now().timestamp() - start_time
        minutes = int(time_taken // 60)
        seconds = int(time_taken % 60)
        formatted_time = f"{minutes} min {seconds} sec" if minutes > 0 else f"{seconds} sec"

        for question in questions:
            selected_answer = request.POST.get(f"q{question.id}")
            is_correct = selected_answer == question.correct_option
            if is_correct:
                correct_answers += 1

            results.append({
                'question': question.question,
                'selected_answer': selected_answer,
                'correct_answer': question.correct_option,
                'is_correct': is_correct,
                'description': question.description,  

            })

        percentage = (correct_answers / total_questions) * 100 if total_questions else 0
        feedback = "Excellent!" if percentage >= 80 else "Good job!" if percentage >= 50 else "Keep practicing!"

        # Save result to database
        Scoreboard.objects.create(
            user=request.user if request.user.is_authenticated else None,
            sport=sport,
            level=level,
            percentage=percentage,
            speed=formatted_time,
            feedback=feedback
        )

        # Store result in session (use 'quiz_result' consistently)
        request.session['quiz_result'] = {
            'sport_name': sport.name,
            'level_name': level.name,
            'score': correct_answers,
            'percentage': round(percentage, 2),
            'feedback': feedback,
            'speed': formatted_time,
            'results': results
        }

        return redirect('sport_facts', sport_id=sport.id, level_id=level.id)

    # Handle GET request (when clicking "View Scoreboard")
    result_data = request.session.get('quiz_result')  # Ensure correct key here
    if result_data:
        result_data['sport_id'] = sport_id
        result_data['level_id'] = level_id
        return render(request, 'my_app/quiz_result.html', result_data)

    # No result data, redirect back to quiz
    return redirect('quiz_page', sport_id=sport_id, level_id=level_id)

def view_answers(request, sport_id, level_id):
    # Retrieve the quiz results from session (ensure correct key)
    results = request.session.get('quiz_result', {}).get('results', [])

    context = {
        'sport_id': sport_id,
        'level_id': level_id,
        'results': results
    }
    return render(request, 'my_app/view_answers.html', context)
