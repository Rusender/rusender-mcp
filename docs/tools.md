# Инструменты MCP-сервера RuSender

106 инструментов, сгруппированных по разделам. Имена приведены без префикса сервера —
префикс назначается клиентом при подключении и может меняться, поэтому в навыках и
скриптах его не стоит хардкодить.

## Рассылки (campaigns)

| Инструмент | Что делает |
|---|---|
| `public_campaigns_list` | Список кампаний аккаунта |
| `public_campaigns_get_by_id` | Кампания по ID, с опциональной статистикой |
| `public_campaigns_create` | Создать кампанию в статусе черновика |
| `public_campaigns_update` | Обновить черновик |
| `public_campaigns_delete` | Удалить черновик |
| `public_campaigns_schedule` | Запустить черновик: отправка на модерацию и в очередь |
| `public_campaigns_pause` | Приостановить идущую отправку (уже переданные письма не отзываются) |
| `public_campaigns_resume` | Продолжить приостановленную отправку |
| `public_campaigns_archive` | Убрать завершённую кампанию в архив |
| `public_campaigns_unarchive` | Вернуть кампанию из архива |
| `public_campaigns_ab_test_preview` | Как распределятся контакты между вариантами A/B |
| `public_campaigns_chunks_preview` | Как разобьётся отправка на части |
| `public_campaigns_get_activity` | Открытия и клики по периодам |
| `public_campaigns_get_link_clicks` | Клики в разбивке по ссылкам |
| `public_campaigns_get_stats_by_domains` | Статистика по почтовым системам получателей |
| `public_campaigns_recipients` | Получатели кампании с фильтром по статусу и SMTP-ответом для ошибок |

## Темы рассылок (campaign topics)

| Инструмент | Что делает |
|---|---|
| `public_campaign_topics_list` | Темы рассылок аккаунта (их видят подписчики на странице отписки) |
| `public_campaign_topics_get_by_id` | Тема по ID |
| `public_campaign_topics_update` | Переименовать тему |

## Контакты (contacts)

| Инструмент | Что делает |
|---|---|
| `public_contacts_list` | Поиск контактов с фильтрами и пагинацией |
| `public_contacts_get_by_id` | Контакт по идентификатору |
| `public_contacts_update` | Обновить имя, телефон и другие атрибуты |
| `public_contacts_delete` | Удалить контакт из всех списков |
| `public_contacts_bulk_delete` | Массовое удаление по списку ID |
| `public_contacts_remove_from_all_lists` | Убрать из всех списков без удаления |
| `public_contacts_unsubscribe` | Отписать глобально |
| `public_contacts_subscribe_back` | Отменить отписку, которую поставил сам отправитель. Контакт, отписавшийся сам, не возвращается (409) |
| `public_contacts_statistics` | Сводная статистика по базе |
| `public_contacts_api_sending_history` | История транзакционных отправок |
| `public_contacts_distribution_sending_history` | История отправок в рассылках |
| `public_contacts_file_imports_create` | Импорт из файла, шаг 1: превью строк и переменные списка |
| `public_contacts_file_imports_start` | Импорт из файла, шаг 2: сопоставление колонок и запуск |
| `public_contacts_file_imports_get_by_id` | Статус и итоги импорта из файла |

## Списки (lists)

| Инструмент | Что делает |
|---|---|
| `public_lists_list` | Все списки контактов |
| `public_lists_get_by_id` | Список по ID |
| `public_lists_create` | Создать список |
| `public_lists_update` | Обновить список |
| `public_lists_delete` | Удалить список |
| `public_lists_statistics` | Статистика контактов в списке |
| `public_lists_contacts_list` | Контакты внутри списка |
| `public_lists_contacts_create` | Создать контакт или переиспользовать существующий |
| `public_lists_contacts_add` | Добавить существующие контакты в список |
| `public_lists_contacts_import` | Импорт до 1000 контактов за раз |
| `public_lists_contacts_update` | Обновить контакт в контексте списка, включая переменные |
| `public_lists_contacts_move` | Атомарно перенести контакты в другой список |
| `public_lists_contacts_remove` | Убрать контакты из списка без удаления |

## Сегменты (segments)

| Инструмент | Что делает |
|---|---|
| `public_segments_list` | Сегменты с условиями |
| `public_segments_get_by_id` | Сегмент по ID |
| `public_segments_create` | Создать сегмент с произвольным набором условий |
| `public_segments_update` | Обновить сегмент |
| `public_segments_list_filters` | Какие поля доступны для условий |
| `public_segments_list_filter_values` | Значения для условий со справочником (почтовые системы) |

## Переменные (variables)

| Инструмент | Что делает |
|---|---|
| `public_variables_list` | Переменные списка |
| `public_variables_create` | Создать переменную |
| `public_variables_update` | Обновить имя или значение по умолчанию |
| `public_variables_delete` | Удалить переменную и все её значения |

## Шаблоны (templates)

| Инструмент | Что делает |
|---|---|
| `public_templates_list_v2` | Шаблоны аккаунта |
| `public_templates_get_by_id` | Шаблон с HTML-содержимым |
| `public_templates_create` | Создать HTML-шаблон |
| `public_templates_update` | Обновить HTML-шаблон |
| `public_templates_delete` | Удалить шаблон |
| `public_templates_list` | Устаревший вариант списка, оставлен для совместимости |

## Отправители и домены

| Инструмент | Что делает |
|---|---|
| `public_senders_list` | Адреса отправителей |
| `public_senders_get_by_id` | Отправитель по ID |
| `public_senders_create` | Добавить адрес отправителя |
| `public_senders_resend_confirmation` | Переотправить письмо подтверждения |
| `public_domains_list` | Домены с DNS-записями |
| `public_domains_get_by_id` | Домен по ID |
| `public_domains_create` | Добавить домен и сгенерировать DKIM, SPF, DMARC |
| `public_domains_verify` | Проверить DNS-записи домена |
| `public_domains_delete` | Удалить неподтверждённый домен |
| `public_domains_set_return_path` | Свой Return-Path (bounce-домен) на поддомене |
| `public_domains_delete_return_path` | Вернуть Return-Path по умолчанию |
| `public_domains_set_tracking` | Свой поддомен для ссылок, пикселя и отписки |
| `public_domains_delete_tracking` | Отключить трекинговый поддомен |

## Транзакционные письма

| Инструмент | Что делает |
|---|---|
| `public_emails_send` | Отправить письмо: HTML, текст или сохранённый шаблон, с вложениями |
| `public_emails_list` | Отправленные транзакционные письма со статусами получателей |
| `public_emails_get` | Письмо по ID: статус каждого получателя и первые события |
| `public_emails_list_recipients` | Поиск по истории отправок: строка на получателя, фильтры по потоку, статусу, датам |
| `public_emails_get_recipient` | Доставка одному получателю, включая SMTP-ответ |
| `public_emails_get_recipient_events` | Все события получателя: открытия, клики, итоговый статус |
| `public_sending_keys_list` | Потоки отправки аккаунта (в API — `sending keys`) |
| `public_sending_keys_get` | Поток по ID |
| `public_sending_keys_create` | Создать поток для подтверждённого домена (сразу готов к отправке) |
| `public_sending_keys_update` | Переименовать, сделать основным потоком домена, настроить трекинг и One-Click Unsubscribe |
| `public_sending_keys_delete` | Удалить поток |
| `public_sending_keys_get_stats` | Агрегированная статистика потока за период |

## Файлы (files)

| Инструмент | Что делает |
|---|---|
| `public_files_upload_sessions_create` | Сессия загрузки: вложения или файл базы для импорта |
| `public_files_upload_sessions_get` | Статус сессии загрузки и ID загруженных файлов |
| `public_files_list` | Загруженные файлы, поиск по имени |
| `public_files_get_by_id` | Метаданные файла |

## Папки, вебхуки, цепочки

| Инструмент | Что делает |
|---|---|
| `public_folders_list` | Папки кампаний |
| `public_folders_get_by_id` | Папка по ID |
| `public_folders_create` | Создать папку |
| `public_folders_update` | Обновить папку |
| `public_folders_delete` | Удалить папку |
| `public_folders_campaigns_add` | Положить кампании в папку |
| `public_folders_campaigns_remove` | Убрать кампании из папки |
| `public_webhooks_list` | Вебхуки аккаунта |
| `public_webhooks_get_by_id` | Вебхук по ID |
| `public_webhooks_create` | Создать вебхук |
| `public_webhooks_update` | Частично обновить вебхук |
| `public_webhooks_delete` | Удалить вебхук |
| `public_webhooks_rotate_secret` | Выпустить новый секрет подписи |
| `public_webhooks_test` | Отправить тестовое событие на URL вебхука |

## Аккаунт

| Инструмент | Что делает |
|---|---|
| `public_me_billing_get` | Тарифы и остатки квот: рассылки и транзакционные письма |

---

Полное описание параметров и форматов ответов — в
[документации Email API](https://rusender.ru/developer/api/email/).
