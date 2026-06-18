{% load static %}
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Генератор Moodle XML{% endblock %}</title>
    <link rel="stylesheet" href="{% static 'css/app.css' %}">
</head>
<body>
<header class="site-header">
    <nav class="nav container-wide" aria-label="Основная навигация">
        <a class="brand" href="{% url 'index' %}" aria-label="На главную">
            <span class="brand-mark">MX</span>
            <span>
                <strong>Moodle XML Generator</strong>
                <small>LLM · Django · Moodle</small>
            </span>
        </a>
        <div class="nav-links">
            <a href="{% url 'index' %}">Генератор</a>
            <a href="/admin/">Админ-панель</a>
            {% if user.is_authenticated %}
                <span class="user-chip">{{ user.username }}</span>
                <a href="{% url 'logout' %}">Выйти</a>
            {% else %}
                <a href="{% url 'login' %}">Войти</a>
                <a class="btn btn-small" href="{% url 'register' %}">Регистрация</a>
            {% endif %}
        </div>
    </nav>
</header>

{% if messages %}
<section class="messages container-wide" aria-label="Сообщения системы">
    {% for message in messages %}
        <div class="alert alert-{{ message.tags }}">{{ message }}</div>
    {% endfor %}
</section>
{% endif %}

<main>
    {% block content %}{% endblock %}
</main>

<footer class="footer">
    <div class="container-wide footer-grid">
        <span>Дипломный проект: генерация вопросов для Moodle XML</span>
        <span>Frontend · Backend · XML · Deploy</span>
    </div>
</footer>

<script src="{% static 'js/app.js' %}"></script>
{% block scripts %}{% endblock %}
</body>
</html>
