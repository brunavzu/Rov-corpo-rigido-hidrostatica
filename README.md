# Corpo Rígido e Hidrostática de um ROV Submarino

Modelagem computacional da dinâmica de corpo rígido e do restauro hidrostático de um Veículo Operado Remotamente (ROV), desenvolvida pela **Equipe G1** na disciplina **CTIA62 (ACCS/STEM)** no âmbito da **Plataforma de Robótica Oceânica Aberta (PROA — ICTI/UFBA)**.

## Apresentação em Vídeo
Assista à explicação do projeto, da modelagem física e dos resultados das simulações:
- [Assistir ao vídeo explicativo no YouTube] 
https://youtu.be/VI4K7hKfkEs
## O que foi desenvolvido
- **Matriz de Massa e Inércia (6 × 6):** implementação da função `rigid_body_mass` para um ROV modelado como caixa homogênea com 6 graus de liberdade.
- **Termo Hidrostático de Fossen:** implementação da função `restoring_g` calculando forças e momentos restauradores a partir do peso, empuxo e separação vertical entre o centro de gravidade e o centro de flutuação (**separação BG**).
- **Validação Automatizada:** aprovação integral na suíte de testes com `pytest` (`4 passed`).
- **Simulações e Análise de Estabilidade:** ensaios a partir de 30° de inclinação inicial em *roll* para seis valores de separação BG (0, 1, 2, 3, 5 e 8 cm), confrontados com o modelo teórico de oscilador de segunda ordem.

## Principal Conclusão
Sem separação vertical (BG = 0 cm), o ROV não gera momento restaurador e permanece inclinado. Com BG > 0, aumentar a separação reduz o período de oscilação e aumenta o *overshoot*, mas **não acelera a taxa de decaimento** sob amortecimento linear, que permanece constante em aproximadamente 1,9512 s⁻¹.

## Arquivos do Repositório
- [`rov_hidrostatica .ipynb`](<./rov_hidrostatica .ipynb>) — Notebook com a implementação, testes e gráficos no Google Colab.
- [`body.py`](./body.py) — Módulo Python implementado pela equipe (`rigid_body_mass` e `restoring_g`).
- [`Relatório Hidrostática.pdf`](<./Relatório Hidrostática.pdf>) — Relatório técnico completo.

## Tecnologias Utilizadas
- Python 3
- Google Colab
- NumPy, Matplotlib e Pytest

## Arquivos do Repositório
- [`rov_hidrostatica .ipynb`](<./rov_hidrostatica .ipynb>) — Notebook com a implementação, testes e gráficos no Google Colab.
- [`body.py`](./body.py) — Módulo Python implementado pela equipe (`rigid_body_mass` e `restoring_g`).
- [`Relatório Hidrostática.pdf`](<./Relatório Hidrostática.pdf>) — Relatório técnico completo.

## Tecnologias Utilizadas
- Python 3
- Google Colab
- NumPy, Matplotlib e Pytest
