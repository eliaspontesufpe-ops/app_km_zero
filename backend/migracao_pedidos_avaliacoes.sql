-- Aplicar APENAS em banco de teste após backup.
-- Não altera a chave id dos pedidos nem os registros históricos.
-- A numeração 1, 2, 3... é calculada por conta na consulta à API.
-- Avaliação opcional vinculada a cada pedido concluído.
CREATE TABLE IF NOT EXISTS avaliacoes_pedidos (
    id_pedido BIGINT UNSIGNED NOT NULL PRIMARY KEY,
    id_comprador BIGINT UNSIGNED NOT NULL,
    nota TINYINT UNSIGNED NOT NULL,
    comentario VARCHAR(500) NOT NULL DEFAULT '',
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;
-- Requer status de pedidos que aceite 'ATENDIDO' e 'CONCLUIDO'.
-- Confira o tipo da coluna antes de atualizar. Se VARCHAR(30) ou maior, não altere.
-- Se for ENUM, acrescente os estados mantendo os estados atuais.
