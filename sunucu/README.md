# Bildirim sunucusu (Supabase projesi "qadam", eu-central-1)
- Edge function `push` (verify_jwt kapalı): /subscribe, /unsubscribe, /tick (x-cron-key gerekir), /key.
- Tablolar: push_subs, push_jobs, app_config (RLS açık, politika yok; yalnızca servis rolü erişir).
- pg_cron işi `qadam-push-tick` her dakika /tick çağırır (pg_net).
- VAPID anahtarları ve cron anahtarı app_config tablosunda; bu depoda tutulmaz.
