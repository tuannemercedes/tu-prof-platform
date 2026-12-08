create extension if not exists pg_cron;
-- Todo dia às 00:15 (Bahia): tira do Espanhol Chave quem terminou o plano do Portal.
select cron.schedule('encerrar-incluidos-do-portal', '15 3 * * *', $$select public.encerrar_incluidos_do_portal()$$);
