## Workshop 2: Person of Interest Investigation (Aina and Marc Clotet)

**Method:** Maltego was used for Google Dorking on both names and on Funicular Films, IBM Watson entity extraction, and the To Email Addresses and To Phone Numbers transforms on contact pages. Only sourced claims and business contacts are included.

## Summary

**Key locations.** Both were born in Barcelona, Spain, according to Wikipedia. Funicular Films, their production company, names Barcelona as its founding location, but its team page gives no headquarters address.

**Organisational affiliation.** Funicular Films, a Barcelona production company created in 2021, has founding partners Aina Clotet, Jan Andreu, Marc Clotet and Marta Baldó (Funicular Films, n.d.).

**Aina Clotet.** Spanish actress and director known for Catalan TV, including *Estació d'enllaç* and *Infidels* (Wikipedia, n.d.). She directs and stars in *Alive* (Catalan: *Viva*), a 2026 drama selected for Cannes Critics' Week (Wikipedia, n.d.).

**Marc Clotet.** Spanish actor and model, known for *El cor de la ciutat* and *Física o química* (Wikipedia, n.d.).

## Findings

| Finding | Source | What it shows |
| --- | --- | --- |
| Official site: Aina Clotet | https://www.ainaclotet.com/i/es/ | Describes itself as her official website. Not independently confirmed. |
| Site currency: Aina Clotet | https://www.ainaclotet.com/i/es/ | The newest highlighted item is from 2018, so the site may be out of date. |
| Official site: Marc Clotet | http://www.marc-clotet.com/ (Wikipedia) | Not reachable on 2026-11-18 or 2026-11-19. Not confirmed as current. |
| Company: Funicular Films | https://funicularfilms.com/about-us/ | Production company founded in Barcelona in 2021. |
| Team | https://funicularfilms.com/team/ | Lists Aina Clotet, Marc Clotet, Jan Andreu and Marta Baldó as co-founders. |
| Team: other people | https://funicularfilms.com/team/ | Marta Baldó (co-founder, executive producer; produced 'This Is Not Sweden' and 'Viva'), Jan Andreu (co-founder, CEO and owner of Andge Investments), Jordina Casals (executive production coordinator since 2021). |
| Marc Clotet's 2017 official site | Wayback Machine, marcclotet.com, 29 June 2017 | Footer says "Esta es la WEB OFICIAL del actor Marc Clotet" and lists both domains. |

The official-site descriptions are the sites' own statements and were not independently verified.

## Funicular Films entities

Entities were checked against the About Us and Team pages.

| Entity | Type | What the source shows |
| --- | --- | --- |
| Funicular Films | Company | Production company founded in Barcelona in 2021 (About Us page). |
| Andge Investments | Company | Owned by Jan Andreu, who is CEO (Team page). |
| Aina Clotet | Person | Co-founder; actress, director and screenwriter (Team page). |
| Marc Clotet | Person | Co-founder; actor and producer (Team page). |
| Jan Andreu | Person | Co-founder; business executive, CEO (Team page). |
| Marta Baldó | Person | Co-founder; independent executive producer (Team page). |
| Barcelona | Location | Named as the company's founding location (About Us page). |
| This Is Not Sweden | Title | A TV series co-created by Aina Clotet. Kept for reference only; no filming location is given. |
| Mar Coll | Not verified | No person with this name appears on the About Us or Team pages, so it is not used. |

## Contact details found

### Aina Clotet website

Source: ainaclotet.com/author/admin/page/3 and /i/es/, checked 18 to 19 November 2026.

| Type | Value | What the page shows |
| --- | --- | --- |
| Email | aina@funicularfilms.com | Listed under "Me" in the ainaclotet.com contact section. The address uses the domain of Funicular Films, the company Aina co-founded. |
| Phone | +34 620 15 66 04 | Matches the Spanish representation contact (Paper Street Actors, Barcelona) on the /i/es/ page. |
| Phone | +1 310 858 3200 | Matches the US representation contact (Affirmative Entertainment, Los Angeles) on the /i/es/ page. |
| Phone (fax) | +1 310 858 8999 | Listed on the /i/es/ page as the fax number for Affirmative Entertainment, not a voice line. |

### Marc Clotet archive (2017)

Source: marcclotet.com snapshot, 29 June 2017 (Wayback Machine), checked 2026-11-19.

The footer calls the site the official website of actor Marc Clotet and lists two domains: www.marc-clotet.com and www.marcclotet.com.

Representation listed on the site in 2017:

| Territory | Representative (as listed in 2017) |
| --- | --- |
| Spain | Joserra Cadiñanos (Madrid); info@joserracadinanos.es; www.joserracadinanos.es |
| Italy | Soli & associati s.r.l. (Rome); gianluca@solieassociati.it; www.solieassociati.it |
| USA | Affirmative Entertainment (Los Angeles); +1 310 858 3200; fax +1 310 858 8999 |

These listings are from 2017 and may be out of date.

## Limitations

- The live marc-clotet.com and marcclotet.com sites returned Not Found on the check dates, so the 2017 archive is the most recent evidence.
- Wikipedia's birthplace claim was not checked against primary sources, and Wikipedia pages change over time.
- Maltego results that could not be matched to verified pages were not used, including people with the same surname.

## Reflection on the tool

Maltego made relationships visible quickly, but its matching was weak, so I checked each result by hand. The graph served as a list of leads that still had to be checked against the source pages.

## Conclusion

The evidence supports a link between Aina and Marc Clotet through Funicular Films and a Barcelona base. Their personal sites could not be confirmed.

## Screenshots

![Maltego graph, Aina Clotet and Marc Clotet](screenshots/W2_03.png)

Figure 1: Maltego graph of Aina and Marc Clotet.

![Maltego graph, Funicular Films](screenshots/W2_04.png)

Figure 2: Maltego graph of Funicular Films.

![Aina Clotet contact page](screenshots/W2_05.png)

Figure 3: Aina Clotet contact page, checked 18 to 19 November 2026.

![Wayback Machine archive of marcclotet.com](screenshots/W2_02.png)

Figure 4: Archive of marcclotet.com, snapshot of 29 June 2017.

![Footer of the marcclotet.com snapshot](screenshots/W2_01.png)

Figure 5: Footer of the 2017 snapshot.

![Live marcclotet.com returned Not Found](screenshots/W2_06.png)

Figure 6: Live marcclotet.com, checked 2026-11-19. Not Found.

## Sources

- Wikipedia (n.d.) *Aina Clotet*. Available at: https://en.wikipedia.org/wiki/Aina_Clotet.
- Wikipedia (n.d.) *Marc Clotet*. Available at: https://en.wikipedia.org/wiki/Marc_Clotet.
- Funicular Films (n.d.) *About us*. Available at: https://funicularfilms.com/about-us/. Funicular Films (n.d.) *Team*. Available at: https://funicularfilms.com/team/.
- Wayback Machine (2017) *marcclotet.com*, snapshot of 29 June 2017. Available at: https://web.archive.org/web/20170629172613/http://www.marcclotet.com/.
