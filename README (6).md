# VôLanchar

![Logo do VôLanchar](app/assets/logo_volanchar.png)

**Versão 0.9.2 | Android | Projeto acadêmico — UFRPE
O lanche pertim. O bucho chein.**

**O lanche pertim. O bucho chein.**

O **VôLanchar** é um aplicativo Android desenvolvido para aproximar vendedores de lanches e a comunidade universitária da Universidade Federal Rural de Pernambuco (UFRPE), campus Recife.

A plataforma facilita a divulgação de produtos, a localização de pontos fixos de venda, a consulta de cardápios e a organização de pedidos, permitindo que compradores e vendedores se comuniquem pelo WhatsApp para pedidos e pelo chat interno para solicitações de novos produtos.

Desenvolvido como projeto acadêmico por estudantes do curso de **Licenciatura em Computação da UFRPE**, na disciplina de Engenharia de Software, o aplicativo busca oferecer uma solução simples, acessível e prática para a comercialização de lanches no ambiente universitário.

## 1. Funcionalidades

### 1.1. Para quem compra

- Criar uma conta com nome, e-mail, telefone e senha.
- Entrar utilizando e-mail ou telefone e senha.
- Recuperar o acesso por meio de código enviado ao e-mail cadastrado.
- Alternar entre os perfis de comprador e vendedor na mesma conta.
- Consultar o mapa interativo do campus Recife da UFRPE.
- Visualizar os nove pontos fixos de venda disponíveis no aplicativo.
- Consultar vendedores, estabelecimentos e produtos cadastrados.
- Pesquisar e visualizar ofertas, descrições, preços e fotografias dos produtos.
- Adicionar produtos ao carrinho e alterar quantidades.
- Consultar o valor total antes de finalizar uma solicitação.
- Registrar pedidos e consultar seus detalhes e histórico.
- Encaminhar os pedidos diretamente ao vendedor pelo WhatsApp.
- Acessar e atualizar informações do perfil.
- Confirmar o recebimento de pedidos atendidos e avaliar compras concluídas.
- Consultar a média e a quantidade de avaliações do vendedor.
- Salvar produtos de interesse e consultar a lista Salvos.
- Solicitar novos produtos pelo chat interno e consultar o histórico das conversas.

### 1.2. Para quem vende

- Utilizar a mesma conta para acessar o perfil de vendedor.
- Cadastrar e atualizar o nome do estabelecimento.
- Selecionar um dos pontos fixos de venda da UFRPE.
- Informar o WhatsApp para receber solicitações.
- Ativar ou desativar a disponibilidade por meio da opção **“Vendendo agora”**.
- Cadastrar produtos com nome, descrição, preço e fotografia opcional.
- Visualizar o próprio cardápio.
- Editar informações dos produtos cadastrados.
- Pausar e reativar produtos.
- Excluir produtos do cardápio.
- Consultar pedidos recebidos e seus detalhes.
- Gerenciar as informações da loja e do perfil.
- Marcar pedidos como atendidos.
- Consultar a média e a quantidade de avaliações recebidas em Minhas avaliações.
- Receber e responder solicitações de novos produtos pelo chat.

### 1.3. Gerenciamento de conta

- Cadastro e autenticação de usuários, incluindo login Google.
- Recuperação de senha por e-mail.
- Atualização de informações pessoais.
- Alteração de senha.
- Gerenciamento de fotografia de perfil.
- Exclusão de conta, conforme as regras implementadas no sistema.
- Alternância entre os modos comprador e vendedor sem necessidade de criar outra conta.

### 1.4. Funcionalidades complementares

A versão 0.9.0, desenvolvida para a 3ª VA, incorpora três requisitos:

- **RF15 — Avaliação de vendedores:** nota inteira de 1 a 5, comentário opcional e média das avaliações de compras concluídas.
- **RF16 — Produtos salvos:** lista individual persistente, sem duplicidade, inclusive quando um produto fica temporariamente indisponível.
- **RF17 — Chat para solicitação de novos produtos:** conversas entre comprador e vendedor, com histórico persistente e atualização periódica a cada cinco segundos enquanto a conversa está aberta. O chat não substitui o encaminhamento de pedidos pelo WhatsApp.

A integração com o Google está validada no dispositivo Android.

## 2. Mapa interativo da UFRPE

O VôLanchar disponibiliza um mapa interativo do campus Recife, desenvolvido com recursos do Kivy e integração com dados cartográficos.

O mapa apresenta nove pontos fixos de venda:

1. Biblioteca Central;
2. Biblioteca Setorial;
3. CEAGRI II / DC;
4. CEGEN;
5. CEGOE;
6. DEAGRI;
7. Departamento de Medicina Veterinária (DMV);
8. Reitoria;
9. Restaurante Universitário (RU).

Os usuários podem consultar os pontos, movimentar o mapa, utilizar os controles de zoom e acessar as ofertas relacionadas aos locais cadastrados.

**Importante:** o VôLanchar trabalha com pontos fixos de venda. O aplicativo não realiza rastreamento da localização pessoal dos usuários nem depende de GPS em tempo real.

## 3. Como funciona

### Para compradores

1. **Cadastre-se:** crie uma conta ou entre com suas credenciais.
2. **Escolha seu perfil:** selecione o modo comprador.
3. **Encontre:** consulte o mapa, os pontos fixos e os vendedores disponíveis.
4. **Explore:** visualize os produtos, preços, descrições e fotografias.
5. **Monte seu pedido:** adicione os produtos ao carrinho e confira o valor total.
6. **Solicite:** registre o pedido e encaminhe a mensagem ao vendedor pelo WhatsApp.
7. **Acompanhe:** consulte os pedidos registrados e confirme o recebimento quando atendidos.
8. **Avalie:** após concluir a compra, registre uma avaliação.
9. **Salve e converse:** guarde produtos de interesse e solicite novos produtos pelo chat.

### Para vendedores

1. Entre no aplicativo e selecione o modo vendedor.
2. Configure o nome do estabelecimento e o WhatsApp.
3. Escolha um dos pontos fixos de venda.
4. Cadastre os produtos disponíveis no cardápio.
5. Ative a opção **“Vendendo agora”** para disponibilizar sua loja nas consultas.
6. Gerencie produtos e pedidos, marcando pedidos atendidos.
7. Consulte suas avaliações e responda às solicitações recebidas pelo chat.

O VôLanchar **não realiza pagamentos dentro do aplicativo**. A negociação, a forma de pagamento e a retirada dos produtos são acordadas diretamente entre comprador e vendedor.

## 4. Tecnologias utilizadas

| Componente | Tecnologia |
|---|---|
| Aplicativo Android | Python e Kivy |
| Interface gráfica | Kivy e componentes personalizados |
| Compilação Android | Buildozer e python-for-android |
| Ambiente de compilação | Ubuntu em WSL2 |
| API | Python e Flask |
| Servidor de aplicação | Gunicorn |
| Hospedagem do backend | Render |
| Banco de dados em nuvem | TiDB Cloud, compatível com MySQL |
| Banco de desenvolvimento | MySQL |
| Comunicação | API REST por HTTPS |
| Mapa interativo | Kivy Garden MapView e dados do OpenStreetMap |
| Integração cartográfica externa | Google Maps |
| Comunicação de pedidos | WhatsApp |
| Solicitações de novos produtos | Chat interno via API REST e polling |
| Recuperação de senha | Google Apps Script (envio de código por e-mail) |
| Testes automatizados | unittest e mocks |
| Controle de versão | Git e GitHub |

### Arquitetura

O VôLanchar utiliza uma arquitetura cliente-servidor.

**Aplicativo Android → API Flask (Render) → Banco de dados (TiDB Cloud)**

O aplicativo apresenta a interface e envia requisições HTTP à API. O servidor processa as operações, realiza as validações necessárias e consulta ou atualiza os dados armazenados no banco.

A comunicação entre o aplicativo e a API ocorre por HTTPS.

## 5. Estrutura do projeto

```text
volanchar-app/
├── app/
│   ├── main.py
│   ├── api.py
│   ├── config.py
│   ├── auth_ui.py
│   ├── ui_theme.py
│   ├── campus_embedded_map.py
│   ├── campus_google_maps.py
│   ├── google_config.py
│   ├── google_maps_config.py
│   ├── requirements-desktop.txt
│   ├── buildozer.spec
│   ├── manifest_extra.xml
│   └── assets/
├── backend/
│   ├── server.py
│   ├── requirements.txt
│   ├── migracao.sql
│   ├── migracao_pedidos_avaliacoes.sql
│   ├── migracao_favoritos.sql
│   └── migracao_chat.sql
├── tests/
│   ├── test_rf05_produtos.py
│   ├── test_rf15_avaliacao_vendedores.py
│   ├── test_rf16_produtos_salvos.py
│   └── test_rf17_chat.py
├── .gitignore
└── README.md
```

A estrutura acima apresenta os principais arquivos do repositório pessoal da versão 0.9.2. A documentação acadêmica e a publicação da APK em Releases ainda estão em preparação.

### Principais componentes

- **main.py:** implementação das telas e das funcionalidades do aplicativo.
- **api.py:** comunicação entre o aplicativo e o backend.
- **config.py:** configuração do endereço público da API.
- **auth_ui.py:** componentes da interface de autenticação.
- **ui_theme.py:** identidade visual e componentes reutilizáveis.
- **campus_embedded_map.py:** implementação do mapa interativo do campus.
- **campus_google_maps.py:** integração com o Google Maps.
- **google_config.py:** configurações relacionadas à autenticação Google.
- **buildozer.spec:** configurações para a compilação Android.
- **server.py:** implementação da API Flask.

## 6. Repositórios e hospedagem

O VôLanchar utiliza uma estrutura de desenvolvimento e implantação independente, permitindo a manutenção do aplicativo e do backend de forma separada.

### Repositório do projeto completo

Este repositório reúne o código-fonte atualizado do VôLanchar, incluindo o aplicativo Android, o backend, os scripts de migração do banco de dados, os testes automatizados e a documentação técnica.

O projeto foi originalmente desenvolvido no contexto da disciplina de Engenharia de Software da UFRPE, contando também com um repositório acadêmico coletivo.

### Backend e hospedagem

O backend, desenvolvido em Python e Flask, é mantido em um repositório independente e hospedado na plataforma Render, com integração ao banco de dados TiDB Cloud.

Essa separação permite atualizar o código-fonte do aplicativo sem interferir diretamente na implantação do servidor.

### API REST

A comunicação entre o aplicativo e o servidor ocorre por meio de uma API REST utilizando HTTPS, responsável por:

- Autenticação e gerenciamento de usuários;
- Consulta aos pontos fixos de venda;
- Gerenciamento de estabelecimentos e produtos;
- Registro e acompanhamento de pedidos;
- Avaliações de vendedores;
- Gerenciamento de produtos salvos;
- Comunicação entre compradores e vendedores;
- Armazenamento e recuperação de fotografias.

A disponibilidade dos serviços depende das condições da infraestrutura de hospedagem em nuvem.

### Banco de dados

O TiDB Cloud é responsável pelo armazenamento persistente dos dados da aplicação. A estrutura atual possui 15 tabelas que contemplam usuários, estabelecimentos, produtos, pedidos, avaliações, produtos salvos, conversas e demais recursos do sistema.

## 7. Instalação no Android

O VôLanchar possui uma versão de testes para dispositivos Android com arquitetura **ARM64 (arm64-v8a)**.

### Versão compilada

- **Aplicativo:** VôLanchar
- **Versão da APK testada:** 0.9.2
- **Arquivo:** `volanchar-0.9.2-arm64-v8a-debug.apk`
- **Data da compilação:** 07/12/2026
- **Tipo:** Debug
- **Arquitetura:** arm64-v8a
- **API mínima configurada:** Android API 24
- **API de compilação:** Android API 36

### Como instalar

1. Acesse a seção Releases deste repositório e baixe a APK da versão 0.9.2.
2. Baixe a versão compatível com seu dispositivo.
3. Abra o arquivo APK no Android.
4. Autorize a instalação dessa origem, caso o sistema solicite.
5. Conclua a instalação e abra o VôLanchar.
6. Conecte-se à internet e utilize as funcionalidades disponíveis.

**Observação:** a APK de depuração é destinada a testes acadêmicos. Não se trata de uma versão de produção distribuída pela Google Play Store.

### Execução local e compilação

**Executar o aplicativo no computador**

Com o Python instalado e o ambiente virtual ativado, execute os seguintes comandos a partir da raiz do projeto:

```bash
python -m pip install -r app/requirements-desktop.txt
python app/main.py
```

O aplicativo utiliza a API hospedada em nuvem, não sendo necessária a instalação de um banco de dados local.

**Executar os testes automatizados**

```bash
python -m pip install -r backend/requirements.txt
python -m unittest discover -s tests -p "test_*.py" -v
```

**Compilar para Android**

Em um ambiente Linux ou Ubuntu/WSL2, com o Buildozer e suas dependências previamente configurados:

```bash
cd app
buildozer -v android debug
```

As configurações de compilação estão disponíveis no arquivo app/buildozer.spec. A APK gerada será disponibilizada na pasta app/bin/.

## 8. Testes e validação

O VôLanchar passou por diversas etapas de testes automatizados e funcionais ao longo do seu desenvolvimento, realizadas em ambiente desktop e em dispositivos Android, abrangendo as funcionalidades, as regras de negócio, a interface e a integração com o servidor e o banco de dados.

Entre as principais verificações realizadas estão:

- Cadastro, autenticação e recuperação de senha.
- Autenticação com Google e seleção de contas.
- Cadastro e validação de telefones com diferentes DDDs.
- Alternância entre os modos comprador e vendedor.
- Gerenciamento de perfil e informações pessoais.
- Navegação e consulta aos pontos fixos de venda no mapa interativo.
- Integração com o Google Maps.
- Configuração de estabelecimentos e disponibilidade de venda.
- Cadastro, edição, exclusão e gerenciamento de produtos.
- Consulta de ofertas, pesquisa e utilização do carrinho.
- Registro, acompanhamento e conclusão de pedidos.
- Encaminhamento de solicitações pelo WhatsApp.
- Sistema de avaliações de vendedores.
- Gerenciamento de produtos salvos.
- Chat entre compradores e vendedores.
- Seleção, armazenamento e atualização de fotografias.
- Validação das regras de negócio e permissões de acesso.
- Comunicação com a API REST hospedada no Render.
- Integração e persistência de dados no TiDB Cloud.
- Responsividade, navegação e organização da interface em celulares e tablets.
- Compilação, instalação e execução do aplicativo em dispositivos Android.
- Testes de regressão após a implementação de funcionalidades e correções.

A versão 0.9.2 obteve aprovação nos 69 testes automatizados e nas 22 verificações funcionais da última rodada de testes em dispositivos Android.

Os testes contribuíram para a identificação e correção de falhas, o aprimoramento da usabilidade e a consolidação das funcionalidades do aplicativo. Algumas verificações complementares permanecem previstas, especialmente quanto à recuperação de senha, à atualização de fotografias entre diferentes dispositivos e à ampliação da compatibilidade com outros modelos Android.

### Documentação acadêmica

- Documento de Requisitos — versão 4.0 (RF01–RF17).
- Plano de Testes — versão 4.0 (CT01–CT62).
- Complemento de Casos de Testes Automatizados — 3ª VA (TA07–TA42, preservando TA01–TA06 no documento anterior).
- Roteiro de Testes Cruzados — 3ª VA (aguardando execução por outra equipe).

Permanecem pendentes os testes complementares de recuperação de senha, a consolidação das evidências e a confirmação do hash da APK e dos dados do dispositivo da última rodada.

## 9. Regras de negócio

O funcionamento do VôLanchar considera as seguintes regras:

- Uma mesma conta pode ser utilizada nos modos comprador e vendedor.
- Cada conta possui, no máximo, uma configuração de vendedor.
- A disponibilidade da loja é controlada pela opção “Vendendo agora”.
- Produtos pausados não devem ser apresentados como disponíveis para compra.
- O carrinho não deve misturar produtos de vendedores diferentes em uma mesma solicitação.
- Os valores dos produtos devem ser registrados no momento da criação do pedido, preservando o histórico.
- O pedido deve ser registrado no sistema antes da tentativa de encaminhamento pelo WhatsApp.
- O envio efetivo da mensagem pelo WhatsApp depende da confirmação do usuário.
- Os pontos de venda são locais previamente cadastrados, sem rastreamento por GPS.
- Somente o comprador vinculado a um pedido concluído pode avaliá-lo, uma única vez.
- A nota deve ser inteira, de 1 a 5; o comentário é opcional e limitado a 500 caracteres.
- A média do vendedor considera avaliações válidas de pedidos concluídos.
- Cada comprador pode salvar um produto uma única vez, mantendo-o salvo durante indisponibilidade temporária.
- Apenas os participantes podem acessar e enviar mensagens em uma conversa.
- O chat é destinado à solicitação de novos produtos, sem substituir o fluxo de pedidos pelo WhatsApp.

## 10. Segurança e privacidade

O projeto adota medidas de proteção relacionadas à autenticação, à comunicação e ao acesso aos dados.

Entre elas:

- Comunicação com a API por HTTPS.
- Autenticação por credenciais e utilização de tokens para acessar recursos privados.
- Validação de operações no servidor.
- Rotas autenticadas para avaliações, favoritos e conversas, com verificação de autorização.
- Separação entre configurações do aplicativo e credenciais privadas do backend.
- Utilização de variáveis de ambiente para informações sensíveis da infraestrutura.

Senhas, tokens privados, credenciais do banco e arquivos `.env` não devem ser publicados no GitHub.

O aplicativo utiliza informações de cadastro e contato necessárias ao funcionamento dos serviços oferecidos.

## 11. Limitações e funcionalidades futuras

O VôLanchar está em evolução. Algumas funcionalidades ainda podem necessitar de aperfeiçoamentos ou validações adicionais.

Entre os recursos previstos ou considerados para versões futuras estão:

- Sistema de favoritos para vendedores.
- Notificações relacionadas aos pedidos.
- Dashboard com indicadores de vendas.
- Ampliação dos recursos de avaliações já implementados.
- Melhorias na experiência de navegação e acessibilidade.
- Aperfeiçoamentos da autenticação com Google.
- Ampliação dos testes de compatibilidade com diferentes dispositivos Android.

Não fazem parte do MVP atual o pagamento integrado, o rastreamento por GPS em tempo real e um serviço próprio de entregas.

## 12. Estado de desenvolvimento

**Versão de referência: 0.9.2 — MVP Android.**

O VôLanchar possui os principais fluxos de comprador e vendedor implementados, integração com uma API pública e armazenamento de dados na nuvem.

O projeto passou por revisões de interface, banco de dados, funcionalidades e documentação. A APK foi compilada e instalada em um dispositivo Android físico.

Os três novos requisitos foram implementados e validados nos cenários executados. O backend atualizado está publicado no Render. A versão 0.9.2 foi validada no celular e no tablet testados e seu código-fonte foi publicado no repositório no GitHub. Ainda não se trata de uma versão de produção.

## 13. Desenvolvedores

Projeto desenvolvido por estudantes da Universidade Federal Rural de Pernambuco:

- Alceu Domingues Alves
- Elias Pontes Junior
- Jeniffer Cavalcanti de Oliveira
- Sérgio Ricardo Ferreira da Silva Filho
- Wilber Antonio Santos da Silva

**Universidade Federal Rural de Pernambuco (UFRPE)**  
**Curso de Licenciatura em Computação**  
**Disciplina: Engenharia de Software**  
**Docente: Prof.ª Suzana Candido de Barros Sampaio**  
**Recife — Pernambuco, 2026**

## 14. Licença

O código-fonte está disponibilizado conforme os termos do arquivo [LICENSE](https://github.com/JenifferUFRPE/volanchar-app/blob/main/LICENSE.txt).

Consulte o documento para conhecer as condições de uso, modificação, distribuição e atribuição de autoria.
