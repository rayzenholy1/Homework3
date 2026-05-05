from django.shortcuts import render, redirect

FRANCE_HISTORY = {
    1885: {
        'year': 1885,
        'title': 'Франція в 1885 році',
        'description': 'Період Третьої республіки. Франція розширює свої колоніальні володіння в Африці.',
        'events': [
            'Франція укладає договір про протекторат над Того',
            'Розвиток промисловості та залізниць',
            'Період політичної стабільності',
        ]
    },
    1914: {
        'year': 1914,
        'title': 'Франція в 1914 році',
        'description': 'Початок Першої світової війни. Франція вступає в конфлікт проти Німеччини.',
        'events': [
            'Франція оголошує війну Німеччині (3 серпня)',
            'Битва на Марні (вересень)',
            'Західний фронт стабілізується',
            'Франція мобілізує весь потенціал на війну',
        ]
    },
    1924: {
        'year': 1924,
        'title': 'Франція в 1924 році',
        'description': 'Період відновлення після Першої світової війни.',
        'events': [
            'Франція відновлює дипломатичні відносини з СРСР',
            'Економічний розвиток у міжвоєнний період',
            'Культурний розквіт мистецтва та літератури',
        ]
    },
    1956: {
        'year': 1956,
        'title': 'Франція в 1956 році',
        'description': 'Період суецької кризи та початок конфлікту в Алжирі.',
        'events': [
            'Франція залучена в суецьку кризу',
            'Посилення конфлікту в Алжирі',
            'Постколоніальний період Франції',
        ]
    }
}

CITIES_DATA = {
    'Paris': {
        1924: {
            'city': 'Париж',
            'year': 1924,
            'title': 'Париж в 1924 році',
            'description': 'Період розквіту мистецтва. Париж привертає письменників, художників та композиторів.',
            'events': [
                'Проведення Літніх Олімпійських ігор',
                'Розвиток авангардного мистецтва',
                'Період «Шумливих двадцятих»',
            ]
        }
    },
    'Marseille': {
        1956: {
            'city': 'Марсель',
            'year': 1956,
            'title': 'Марсель в 1956 році',
            'description': 'Період розвитку портового міста.',
            'events': [
                'Розвиток торговельного портала',
                'Індустріалізація регіону',
                'Культурна та економічна активність',
            ]
        }
    },
    'Lyon': {
        1850: {
            'city': 'Ліон',
            'year': 1850,
            'title': 'Ліон в 1850 році',
            'description': 'Період промислової революції.',
            'events': [
                'Розвиток текстильної промисловості',
                'Нові технології виробництва',
            ]
        }
    }
}

def history_index(request):
    context = {
        'years': sorted(FRANCE_HISTORY.keys()),
        'title': 'Історія'
    }
    return render(request, 'sfdjhjsdf/history_index.html', context)

def history_detail(request, year):
    if year in FRANCE_HISTORY:
        context = {
            'history': FRANCE_HISTORY[year],
            'title': FRANCE_HISTORY[year]['title']
        }
        return render(request, 'sfdjhjsdf/history_detail.html', context)
    else:
        return redirect('history_index')

def cities_view(request):
    city = request.GET.get('city')
    year = request.GET.get('year')
    
    if city and year:
        try:
            year = int(year)
            if city in CITIES_DATA and year in CITIES_DATA[city]:
                context = {
                    'city_info': CITIES_DATA[city][year],
                    'title': CITIES_DATA[city][year]['title']
                }
                return render(request, 'sfdjhjsdf/city_detail.html', context)
        except ValueError:
            pass
    context = {
        'cities': list(CITIES_DATA.keys()),
        'title': 'Міста'
    }
    return render(request, 'sfdjhjsdf/cities_index.html', context)

def city_detail(request, city, year):
    if city in CITIES_DATA and year in CITIES_DATA[city]:
        context = {
            'city_info': CITIES_DATA[city][year],
            'title': CITIES_DATA[city][year]['title']
        }
        return render(request, 'sfdjhjsdf/city_detail.html', context)
    else:
        return redirect('cities')

