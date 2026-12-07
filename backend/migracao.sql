-- Aplicar primeiro em cópia do banco, após backup.
-- Mantém os pontos anteriores (e suas referências), mas passa a oferecer os oito novos.
INSERT INTO pontos (nome)
SELECT novo.nome FROM (
    SELECT 'CEGEN' AS nome UNION ALL SELECT 'RU' UNION ALL
    SELECT 'Reitoria' UNION ALL SELECT 'Biblioteca Central' UNION ALL
    SELECT 'CEGOE' UNION ALL SELECT 'Biblioteca Setorial' UNION ALL
    SELECT 'CEAGRI II / DC' UNION ALL SELECT 'DEAGRI'
) AS novo
WHERE NOT EXISTS (SELECT 1 FROM pontos p WHERE p.nome=novo.nome);

-- Fotos persistentes no TiDB (o disco do Render Free é temporário).
CREATE TABLE IF NOT EXISTS fotos (
    tipo VARCHAR(10) NOT NULL,
    id_item BIGINT UNSIGNED NOT NULL,
    mime VARCHAR(20) NOT NULL,
    conteudo MEDIUMBLOB NOT NULL,
    atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (tipo,id_item)
) ENGINE=InnoDB;

-- Nome da loja/estabelecimento independente do nome pessoal do vendedor.
CREATE TABLE IF NOT EXISTS nomes_lojas (
    id_usuario BIGINT UNSIGNED NOT NULL PRIMARY KEY,
    nome VARCHAR(120) NOT NULL DEFAULT '',
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Execute uma única vez na base de TESTE (após backup).
-- O histórico em itens_pedido depende dos IDs de produtos, por isso usamos exclusão lógica.
ALTER TABLE produtos ADD COLUMN excluido_em DATETIME NULL;
