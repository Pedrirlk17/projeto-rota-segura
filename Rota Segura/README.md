# Rota Segura — Novo Visual (Python + SQLite)

Este projeto usa como interface o arquivo HTML enviado, preservando o visual, as telas, os formulários, os menus, o mapa ilustrativo e as simulações originais. O servidor HTTP e o armazenamento de backup dos dados são feitos em Python e SQLite.

## Requisitos
- Python 3.9 ou superior
- PyCharm (ou outro editor)
- Não precisa de Java, JDK, Maven, Flask ou instalar bibliotecas externas.

## Como executar no PyCharm (Windows)
1. Extraia o ZIP.
2. Abra a pasta `RotaSegura_NovoVisual` no PyCharm.
3. Abra o terminal com `Alt + F12`.
4. Execute `python --version` para conferir o Python.
5. Execute `python server.py`.
6. Abra `http://localhost:8081` no navegador.

Para encerrar o servidor, volte ao terminal e pressione `Ctrl + C`.

## Contas demonstrativas do protótipo original
- Responsável: `responsavel@demo.com` / `123456`
- Motorista: `motorista@demo.com` / `123456`

Na tela de login, use o botão de preenchimento da conta de demonstração.

## Banco de dados
O SQLite fica em `data/rotasegura.db`. O navegador mantém a experiência interativa original e sincroniza os dados principais do protótipo (`rs_db_v1` e `rs_route_v1`) com o SQLite. Ao abrir em um navegador/perfil sem dados locais, o servidor tenta restaurar o último snapshot salvo.

## Importante sobre o protótipo
- A localização da van e o trajeto são simulações, não GPS real.
- O sistema original usa armazenamento local do navegador para a sessão e preferências.
- O backup SQLite não transforma este protótipo em um sistema de produção; autenticação, controle de acesso, criptografia, notificações e proteção de dados precisam de reforço antes de uso real.
- Use apenas dados fictícios durante os testes.
