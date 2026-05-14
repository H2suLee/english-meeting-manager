# topics.py - 영어 conversation topic 관리 및 선택

import random
from app.history import get_recent_topics

# ─── Topic Pool ───────────────────────────────────────────────
# 각 항목: {"topic": "메인 주제", "questions": ["질문1", "질문2", ...]}
# 새 주제를 추가하려면 이 목록 아래에 같은 형식으로 추가하세요.

TOPIC_POOL = [
    {
        "topic": "Do you prefer city life or countryside life?",
        "questions": [
            "Why do people tend to prefer big cities over rural areas?",
            "What are the biggest advantages of living in the countryside?",
            "Could you live comfortably without public transportation?",
            "What kind of neighborhood do you want to live in?",
            "What place helps you feel the most relaxed?"
        ]
    },
    {
        "topic": "What is your dream country to live in?",
        "questions": [
            "What factors matter most when choosing a country to live in?",
            "Would you ever consider moving abroad permanently?",
            "What do you think is the hardest part about living in a foreign country?",
            "Which country do you think has the best work-life balance?",
            "What would you miss most about Korea if you moved abroad?"
        ]
    },
    {
        "topic": "Do you prefer remote work or working in an office?",
        "questions": [
            "Where do you feel most productive — at home or in the office?",
            "How do you stay motivated when working from home?",
            "What are the biggest challenges of remote work?",
            "Does remote work make teamwork harder or easier?",
            "Do you think remote work will become the new standard in the future?"
        ]
    },
    {
        "topic": "What habit would you most like to change about yourself?",
        "questions": [
            "How long does it really take to build or break a habit?",
            "Have you ever successfully changed a bad habit? How did you do it?",
            "What habit do you think would improve your daily life the most?",
            "Why is it so hard to stick to new habits?",
            "What is one habit you admire in others that you want to develop?"
        ]
    },
    {
        "topic": "What makes a friendship last a long time?",
        "questions": [
            "What qualities do you value most in a close friend?",
            "Is it harder to make friends as an adult? Why or why not?",
            "Have you ever grown apart from a close friend? What happened?",
            "Can you be close friends with someone you only talk to online?",
            "How do you maintain friendships when life gets busy?"
        ]
    },
    {
        "topic": "If money was not important, what job would you do?",
        "questions": [
            "Should people follow their passion or choose a stable career?",
            "What would your ideal workday look like?",
            "Is job satisfaction more important than a high salary?",
            "What job do you think is underrated or underappreciated?",
            "Would you still work hard if you won the lottery?"
        ]
    },
    {
        "topic": "What is your favorite way to spend your free time?",
        "questions": [
            "How do you recharge after a long and tiring week?",
            "Do you prefer spending free time alone or with others?",
            "What is a hobby you have always wanted to try but never started?",
            "Has your idea of fun changed as you have gotten older?",
            "Do you think people today have enough free time?"
        ]
    },
    {
        "topic": "How has social media changed the way we communicate?",
        "questions": [
            "Do you think social media brings people closer together or further apart?",
            "How much time do you spend on social media each day?",
            "What is the biggest negative effect of social media on society?",
            "Should children be allowed to use social media freely?",
            "What would your life look like without social media?"
        ]
    },
    {
        "topic": "What does success mean to you personally?",
        "questions": [
            "Is success mostly about money, happiness, or something else?",
            "Do you think success depends more on talent or hard work?",
            "Have you ever achieved something that felt like real success?",
            "Can you be successful without being happy?",
            "How do society's expectations of success affect people's choices?"
        ]
    },
    {
        "topic": "How important is learning English in today's world?",
        "questions": [
            "Do you think English will always be the dominant global language?",
            "What is the most effective way to improve English speaking skills?",
            "Has your English ability ever helped you in a real situation?",
            "Is it harder to learn a new language as an adult?",
            "What other language do you think will become more important in the future?"
        ]
    },
    {
        "topic": "What is the best way to deal with stress?",
        "questions": [
            "What situations cause the most stress in your daily life?",
            "Do you think modern life is more stressful than life in the past?",
            "What is the difference between healthy stress and harmful stress?",
            "How does regular exercise help with mental health?",
            "What advice would you give to someone feeling completely overwhelmed?"
        ]
    },
    {
        "topic": "What kind of traveler are you?",
        "questions": [
            "Do you prefer planning every detail or traveling spontaneously?",
            "What is the most memorable trip you have ever taken?",
            "Do you prefer traveling alone or with a group?",
            "What has travel taught you about life or yourself?",
            "If you could visit anywhere in the world tomorrow, where would you go?"
        ]
    },
    {
        "topic": "What role does food play in your life and culture?",
        "questions": [
            "What is your favorite comfort food and why?",
            "How has Korean food culture changed over the past 10 years?",
            "Do you enjoy trying food from other countries?",
            "Is there a food you disliked as a child but now enjoy?",
            "What do you think Korean food represents to the world?"
        ]
    },
    {
        "topic": "How do you stay healthy in a busy modern life?",
        "questions": [
            "What is the biggest barrier to living a healthy lifestyle?",
            "Do you think mental health is as important as physical health?",
            "What small daily changes can make the biggest difference in your health?",
            "How important is quality sleep to your overall wellbeing?",
            "What health habits do you wish you had started earlier in life?"
        ]
    },
    {
        "topic": "What are the advantages and disadvantages of technology?",
        "questions": [
            "How has technology changed your daily life in the past 10 years?",
            "What is the one piece of technology you could not live without?",
            "Do you think children spend too much time on screens today?",
            "Which jobs do you think will be replaced by AI in the near future?",
            "Is technology making us more connected or more isolated as humans?"
        ]
    },
    {
        "topic": "How important is education for success in life?",
        "questions": [
            "Do you think the education system in Korea is working well?",
            "Is a university degree still necessary in today's job market?",
            "What is the most valuable thing you learned outside of a classroom?",
            "How has online learning changed access to education?",
            "What important life skills do you wish you had been taught in school?"
        ]
    },
    {
        "topic": "What makes a good leader?",
        "questions": [
            "Is leadership a skill you can learn, or something you are born with?",
            "Describe the best leader you have ever worked with or seen.",
            "What is the difference between a manager and a true leader?",
            "Can someone be a great leader without being naturally confident?",
            "What leadership style do you personally respond best to?"
        ]
    },
    {
        "topic": "How do you handle disagreements or conflict with others?",
        "questions": [
            "Is it generally better to avoid conflict or to face it directly?",
            "What do you think is the key to resolving an argument peacefully?",
            "Has someone else's argument ever changed your mind completely?",
            "How do cultural differences affect how people handle disagreements?",
            "When is it okay to simply agree to disagree?"
        ]
    },
    {
        "topic": "What is your personal relationship with money?",
        "questions": [
            "Would you describe yourself as more of a saver or a spender?",
            "What is the best financial advice you have ever received?",
            "Do you feel comfortable talking openly about money with friends?",
            "How has your attitude toward money changed as you have grown older?",
            "What is the first thing you would do if you suddenly had a lot of money?"
        ]
    },
    {
        "topic": "What does 'home' truly mean to you?",
        "questions": [
            "What makes a house actually feel like a home?",
            "How important is it to live close to your family?",
            "Has the place you call home changed throughout your life?",
            "Do you think it is better to rent or to own a home long-term?",
            "What does your dream home look like?"
        ]
    },
    {
        "topic": "How has the definition of family changed in modern society?",
        "questions": [
            "Do you think family is more or less important to people today than in the past?",
            "How do you balance family responsibilities with your personal goals?",
            "What is one family tradition you want to continue or start?",
            "How have expectations for parents changed in Korean society?",
            "What is the single most important thing parents can teach their children?"
        ]
    },
    {
        "topic": "What motivates you to keep going when things get difficult?",
        "questions": [
            "What is your main source of motivation in life?",
            "How do you push through when you feel like giving up on something?",
            "Has anyone ever motivated you in a powerful or unexpected way?",
            "Do you think motivation mainly comes from inside or outside a person?",
            "What is an important personal goal you are currently working toward?"
        ]
    },
    {
        "topic": "How important is creativity in everyday life?",
        "questions": [
            "Do you consider yourself to be a creative person?",
            "What creative activity do you enjoy most?",
            "Can creativity be taught and developed, or is it a natural gift?",
            "In what ways does creativity help in everyday problem solving?",
            "Does modern society reward or discourage individual creativity?"
        ]
    },
    {
        "topic": "What do you think the future of work will look like?",
        "questions": [
            "How do you think AI will change most jobs within the next 10 years?",
            "Do you believe people will work fewer hours in the future?",
            "What skills will be the most valuable for workers 20 years from now?",
            "Do you think a 4-day work week is a realistic and good idea?",
            "How do you imagine your own career changing over the next decade?"
        ]
    },
    {
        "topic": "How do books, movies, or music influence your life?",
        "questions": [
            "Is there a book, movie, or song that truly changed your perspective?",
            "Do you prefer to read, watch, or listen when you want to relax?",
            "How do stories help us understand people very different from ourselves?",
            "What piece of Korean art or culture are you most proud of?",
            "Can consuming too much media have negative effects on our minds?"
        ]
    },
    {
        "topic": "What are the pros and cons of living alone?",
        "questions": [
            "Have you ever lived alone? What was it like?",
            "What are the biggest benefits of having your own space?",
            "What do people miss most when they live alone?",
            "Do you think more young people are choosing to live alone today? Why?",
            "Would you rather live alone or with roommates, and why?"
        ]
    },
    {
        "topic": "How important is having a morning routine?",
        "questions": [
            "Do you have a regular morning routine? What does it look like?",
            "How does the start of your morning usually affect the rest of your day?",
            "What is one morning habit you think everyone should try?",
            "Are you naturally a morning person or a night owl?",
            "How would you change your mornings if you had complete freedom?"
        ]
    },
    {
        "topic": "What are your thoughts on work-life balance?",
        "questions": [
            "Do you feel you have a good work-life balance right now?",
            "What does work-life balance mean to you personally?",
            "Which country do you think has the best approach to work-life balance?",
            "Is overworking ever justified? In what situations?",
            "What would you sacrifice — or not sacrifice — for your career?"
        ]
    },
    {
        "topic": "How do you think about aging and getting older?",
        "questions": [
            "What are you most looking forward to about growing older?",
            "What concerns you most about aging?",
            "How does Korean culture treat its elderly, and is that changing?",
            "At what age do you feel like you became a true adult?",
            "What advice would you give to your younger self?"
        ]
    },
    {
        "topic": "What role does kindness play in your daily life?",
        "questions": [
            "Can you remember the last time a stranger was unexpectedly kind to you?",
            "Do you think people are generally more kind or less kind than they used to be?",
            "Is it easy to be kind when you are stressed or tired?",
            "How does performing a kind act make you feel?",
            "What is a simple way to bring more kindness into everyday life?"
        ]
    },
]


def generate_topic():
    """
    최근 8주 내 사용된 주제를 피해 새로운 topic을 선택합니다.
    반환값: {"topic": str, "questions": list}
    """
    recent = get_recent_topics(weeks=8)
    available = [t for t in TOPIC_POOL if t["topic"] not in recent]

    # 모든 주제를 다 사용한 경우 전체 풀에서 다시 시작
    if not available:
        print("⚠️  모든 주제를 사용했습니다. 처음부터 다시 선택합니다.")
        available = TOPIC_POOL

    return random.choice(available)
