# Texto bíblico do app: Open Nova Bíblia Viva

**Biblica® Open Nova Bíblia Viva 2007**, © Biblica, Inc.
Licença: [Creative Commons Atribuição-CompartilhaIgual 4.0 Internacional (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br).
Fonte: edição publicada pela Biblica na Digital Bible Library (id `941380703fcb500c`, revisão de 15/05/2025),
obtida da coleção aberta do fetch.bible (`gracious-tech/fetch_collection`, pasta `bibles/por_bib`). Também listada no eBible.org como `poronbv`.

## Alterações feitas para o app
Os arquivos `<n>.json` (n = ordem canônica, 1 = Gênesis … 66 = Apocalipse) foram convertidos do formato USX
para JSON `{capítulo: {versículo: texto}}` com `ferramentas/onbv_usx_para_json.py`:
- notas de rodapé, títulos de livro, o título de seção de Provérbios 10 e as letras hebraicas do Salmo 119 foram omitidos;
- o título de cada salmo foi para a chave `"0"` do capítulo;
- em Cântico dos Cânticos, quem fala ("A Moça:", "O Rei:"…) ficou no começo do versículo;
- espaços normalizados. O texto dos versículos não foi alterado.

Estes arquivos, como adaptação, seguem sob a mesma licença CC BY-SA 4.0.
