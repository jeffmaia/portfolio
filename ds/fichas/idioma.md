# Seletor de idioma

`ToggleGroup` · a pílula PT e EN no Cabeçalho, que leva o leitor à mesma página na outra língua.

Ficha nova, feita junto com a versão em inglês do site. Mora dentro do Cabeçalho e não conta como um dos 15 componentes. Aguarda a sua aprovação.

## Use quando

A página existe nas duas línguas e o leitor precisa trocar de língua sem perder o lugar. Toda página publicada tem par em `en/`, então toda página publicada leva o seletor, sempre no Cabeçalho.

## Não use quando

- A página não tem par na outra língua, como a vitrine, as provas e os estudos. Sem par, o seletor levaria a uma página que não existe.
- O destino é outra página do site. Use o item do menu, no Cabeçalho.
- A ideia é escolher entre opções que mudam o conteúdo da mesma página, como as camadas do Omnichat. Use Abas.

## Anatomia

1. Caixa, `nav.idioma`, obrigatória, com `aria-label` "Idioma" em português e "Language" em inglês.
2. Lista, `ul.idioma__lista` com `role="list"`, a pílula com a borda.
3. Dois itens, PT primeiro e EN depois, cada um num `li`. A língua da página é `span.idioma__item` com `aria-current="true"`. A outra é `a.idioma__item` com `href`, `hreflang` e `lang`.
4. Dentro de cada item, a sigla com `aria-hidden` e o nome da língua num `span.sr`, "Português" ou "English".

Mora em `div.header__acoes`, entre a marca e o botão do menu.

## Variantes

Uma forma só, sempre no papel. A língua atual é tinta cheia com a sigla em papel. A outra fica no papel, só com a sigla.

## Limites

- Um por página, no Cabeçalho.
- Duas línguas. Uma terceira pede outra forma, porque a pílula deixa de caber ao lado do menu em 390px.
- Sigla de duas letras. O nome por extenso só existe para leitor de tela.

## Comportamento

1. **Mouse.** A sigla da outra língua ganha o acento como marca texto atrás das letras, o mesmo retorno do item do menu, em `dur-media` com `ease-saida`. A língua atual não reage, porque não é link.
2. **Toque.** No `:active` a marca texto corre em `dur-rapida` e o item desce 1px. Cada item tem `alvo` (44px) de largura, e a altura chega a `alvo` com a área de toque que passa da pílula onde o ponteiro é o dedo.
3. **Foco.** O anel de 2px em `ring`, igual ao do site.
4. **Movimento.** A troca de língua é uma troca de página, e quem anima a saída é o Carregamento, como em qualquer link do site.
5. **Sem JS.** Funciona igual, porque é link comum.
6. **Movimento reduzido.** A marca texto aparece sem correr.

## Acessibilidade

- O leitor de tela lê "English" ou "Português", não a sigla. O item tem `lang` na própria língua, para a voz certa.
- A língua atual tem `aria-current="true"` e não é link, então não entra no Tab.
- Tinta sobre papel e papel sobre tinta. O acento só aparece como fundo atrás das letras.

## Onde aparece

A Home e os cinco casos, nas duas línguas.

## Vizinhos

- **Cabeçalho.** É a casa do seletor. O menu leva a outras páginas, o seletor leva à mesma página na outra língua.
- **Link.** O seletor é link, mas em forma de pílula, porque mostra também onde o leitor está.

## Par nos posts

Sem par. O post sai numa língua só.

## Código

```html
<nav class="idioma" aria-label="Idioma"><ul class="idioma__lista" role="list">
  <li><span class="idioma__item" aria-current="true" lang="pt-BR"><span aria-hidden="true">PT</span><span class="sr">Português</span></span></li>
  <li><a class="idioma__item" href="en/index.html" hreflang="en" lang="en"><span aria-hidden="true">EN</span><span class="sr">English</span></a></li>
</ul></nav>
```

Estilo em `assets/ds/componentes.css`, em `.header__acoes` e `.idioma`. O HTML sai de `seletor_idioma` em `ds/prova/comum.py`, que o Cabeçalho chama com `idioma=True` só nas páginas publicadas.
