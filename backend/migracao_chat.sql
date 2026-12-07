-- RF17: executar após conferir tipos e backup do banco.
CREATE TABLE IF NOT EXISTS conversas (
 id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
 id_comprador BIGINT UNSIGNED NOT NULL,
 id_vendedor BIGINT UNSIGNED NOT NULL,
 criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
 UNIQUE KEY uq_conversa (id_comprador,id_vendedor),
 KEY idx_conversa_vendedor (id_vendedor),
 FOREIGN KEY (id_comprador) REFERENCES usuarios(id) ON DELETE CASCADE,
 FOREIGN KEY (id_vendedor) REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
CREATE TABLE IF NOT EXISTS mensagens (
 id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
 id_conversa BIGINT UNSIGNED NOT NULL,
 id_remetente BIGINT UNSIGNED NOT NULL,
 texto VARCHAR(1000) NOT NULL,
 criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
 KEY idx_mensagem_conversa (id_conversa,id),
 FOREIGN KEY (id_conversa) REFERENCES conversas(id) ON DELETE CASCADE,
 FOREIGN KEY (id_remetente) REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
