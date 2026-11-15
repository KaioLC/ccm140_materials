## O que acontece com o contador?
- R: A cada requisição GET para /count, a função get_count() executa counter += 1, o que faz o valor do contador aumentar em 1 a cada chamada. 
## Por que é necessário declarar a variável counter como global?
- R: Sem global, a função não altera a variável counter do escopo externo ela cria outra variável local ou pode gerar erro de variável não definida
## Por que esta função não respeita a arquitetura REST?
- R: Porque em REST, requisições GET devem ser “seguras” e não devem causar efeitos colaterais.