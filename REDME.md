🏦 NexoBank — Sistema Bancário em Python

📌 Sobre o projeto

O NexoBank é uma aplicação bancária desenvolvida em Python com foco no aprendizado e na aplicação dos conceitos de Programação Orientada a Objetos (POO).

O sistema permite cadastrar clientes, criar contas correntes, realizar depósitos e saques, consultar extratos e visualizar contas cadastradas.

O projeto foi desenvolvido como parte dos estudos do Bootcamp Luizalabs Python 2ª edição, utilizando como referência os conceitos e requisitos do desafio de sistema bancário.

🎯 Objetivo

O objetivo do projeto é praticar a construção de uma aplicação utilizando classes, objetos, herança, encapsulamento, abstração e organização de funcionalidades.

⚙️ Funcionalidades

- Cadastro de clientes pessoa física.
- Verificação de CPF já cadastrado.
- Abertura de contas correntes.
- Associação de clientes às suas contas.
- Depósitos em conta.
- Saques com verificação de saldo.
- Limite de valor por saque.
- Limite de quantidade de saques.
- Consulta de extrato bancário.
- Consulta de saldo.
- Listagem de contas cadastradas.
- Seleção de conta para realizar operações.

🧱 Estrutura do projeto

O sistema foi desenvolvido utilizando as seguintes classes:

Classe| Responsabilidade
Cliente| Armazena os dados básicos e as contas do cliente.
PessoaFisica| Representa o cliente pessoa física.
Conta| Controla saldo, número, agência e histórico.
ContaCorrente| Implementa as regras específicas da conta corrente.
Historico| Armazena as movimentações realizadas.
Transacao| Define a estrutura abstrata das transações.
Deposito| Executa operações de depósito.
Saque| Executa operações de saque.

🧠 Conceitos de Python aplicados

Durante o desenvolvimento foram utilizados:

- Classes e objetos.
- Construtores ("__init__").
- Herança ("super()").
- Encapsulamento ("@property").
- Métodos de classe ("@classmethod").
- Abstração ("ABC" e "@abstractmethod").
- Polimorfismo.
- Listas e dicionários.
- Funções e estruturas condicionais.
- Tratamento de entradas inválidas.
- Organização de menus com "textwrap".

🛠️ Tecnologias utilizadas

- Python 3
- Biblioteca "textwrap"
- Biblioteca "abc"
- Biblioteca "datetime"
- Visual Studio Code / Acode

▶️ Como executar

1. Clone o repositório:
   
   git clone

   https://github.com/efeitosa398-bot/NexoBank

3. Entre na pasta do projeto:
   
   cd NexoBank

4. Execute a aplicação:
   
   python main.py

Não é necessário instalar bibliotecas externas, pois o projeto utiliza módulos da biblioteca padrão do Python.

📋 Observações

- Os dados são armazenados em memória durante a execução.
- Ao encerrar o programa, os dados cadastrados são perdidos.
- O projeto possui finalidade educacional e não realiza operações financeiras reais.
- A aplicação segue os requisitos de estudo de Programação Orientada a Objetos do desafio bancário.

🚀 Próximas melhorias

- Armazenamento permanente de clientes e contas.
- Validação completa de CPF.
- Implementação de novas modalidades de conta.
- Testes automatizados.
- Melhorias na interface da aplicação.

🙏 Créditos e referências

Este projeto foi desenvolvido durante meus estudos no Bootcamp Luizalabs Python 2ª edição.

A maior parte da estrutura e da lógica inicial do NexoBank foi baseada no código de referência e nas orientações apresentadas pelo professor durante o Bootcamp.

A partir desse exemplo, foram realizadas adaptações e personalizações para fins de estudo, compreensão e evolução dos meus conhecimentos em Python e Programação Orientada a Objetos.

Agradeço ao professor pelo conteúdo, pelas explicações e pelo exemplo que serviram de base para o desenvolvimento deste projeto.

Créditos: Professor do Bootcamp Luizalabs Python 2ª edição.

Finalidade: Projeto educacional, desenvolvido com base no desafio e nos exemplos apresentados durante o curso.

👨‍💻 Autor

Desenvolvido como projeto de aprendizagem em Python e Programação Orientada a Objetos.

Projeto: NexoBank

Formação: Bootcamp Luizalabs Python 2ª edição

---

Este projeto representa minha evolução nos estudos de Python, com foco em transformar conhecimentos de programação em aplicações práticas.
