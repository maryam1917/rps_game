import random
from django.shortcuts import render, redirect

CHOICES = ['rock', 'paper', 'scissors']
EMOJI = {'rock': '🪨', 'paper': '📄', 'scissors': '✂️'}

BEATS = {
    'rock': 'scissors',
    'paper': 'rock',
    'scissors': 'paper',
}


def _get_scores(request):
    return {
        'wins': request.session.get('wins', 0),
        'losses': request.session.get('losses', 0),
        'draws': request.session.get('draws', 0),
    }


def index(request):
    context = {
        'choices': CHOICES,
        'emoji': EMOJI,
        'result': request.session.get('last_result'),
        'user_choice': request.session.get('last_user_choice'),
        'computer_choice': request.session.get('last_computer_choice'),
        'history': request.session.get('history', []),
    }
    context.update(_get_scores(request))
    return render(request, 'game/index.html', context)


def play(request):
    if request.method == 'POST':
        user_choice = request.POST.get('choice')
        if user_choice in CHOICES:
            computer_choice = random.choice(CHOICES)

            if user_choice == computer_choice:
                result = 'draw'
                request.session['draws'] = request.session.get('draws', 0) + 1
            elif BEATS[user_choice] == computer_choice:
                result = 'win'
                request.session['wins'] = request.session.get('wins', 0) + 1
            else:
                result = 'lose'
                request.session['losses'] = request.session.get('losses', 0) + 1

            history = request.session.get('history', [])
            history.insert(0, {
                'user': user_choice,
                'computer': computer_choice,
                'result': result,
            })
            request.session['history'] = history[:5]
            request.session['last_result'] = result
            request.session['last_user_choice'] = user_choice
            request.session['last_computer_choice'] = computer_choice

    return redirect('game-index')


def reset(request):
    for key in ['wins', 'losses', 'draws', 'history', 'last_result',
                'last_user_choice', 'last_computer_choice']:
        request.session.pop(key, None)
    return redirect('game-index')
