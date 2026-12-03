## Workshop 2: Person of Interest Investigation (Aina and Marc Clotet)

**Method:** I read public web pages and used Maltego for the search and extraction steps (screenshots below). I recorded information only from official, company or archived pages, and each claim below cites the page it came from. Claims with no source were left out. Only business contacts are listed.

## Task A: Summary of Aina Clotet and Marc Clotet

**Key locations.** Both were born in Barcelona, Spain, according to Wikipedia. Their production company, Funicular Films, is based in Barcelona. The company's About Us page names Barcelona as its founding location, but the team page gives no headquarters address.

**Organisational affiliation.** Funicular Films is a Barcelona production company created in 2021. Its founding partners are Aina Clotet, Jan Andreu, Marc Clotet and Marta Baldó. Its credits include the TV series *This Is Not Sweden* and the film *Viva*, in which it holds a 40% stake in the production companies. This shared company is the main link between the two people.

**Aina Clotet.** Spanish actress and director, known for Catalan TV, including series on TV3 such as *Estació d'enllaç* and *Infidels*. She directs and stars in *Alive* (Catalan: *Viva*), a 2026 drama selected for Cannes Critics' Week. Her short film *Tiger* was nominated for a Gaudí award in 2015.

**Marc Clotet.** Spanish actor and model, known for *El cor de la ciutat* and *Física o química*. His screen work includes *La Riera*, *Los hombres de Paco*, *Pa negre* and *El tiempo de los monstruos*. His most recent listed title is *Don Quijote in Barcelona* (2026). He co-hosted the Junior Eurovision Song Contest 2024.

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

Pages that returned errors are noted, not replaced by guesses. Official-site claims are treated as claims, not verified facts.

## Entities from the Funicular Films search

Entities were extracted with Maltego's To Entities transform and checked against the About Us and Team pages.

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

### Contact details from Maltego (Aina Clotet website)

Source: ainaclotet.com/author/admin/page/3 and /i/es/, checked 2026-11-18. Values were extracted with Maltego and checked against the page text.

| Type | Value | What the page shows |
| --- | --- | --- |
| Email | aina@funicularfilms.com | Listed on the ainaclotet.com page as a contact for Funicular Films, the company Aina co-founded. This is a company address, not a personal one. |
| Phone | +34 620 15 66 04 | Matches the Spanish representation contact (Paper Street Actors, Barcelona) on the /i/es/ page. |
| Phone | +1 310 858 3200 | Matches the US representation contact (Affirmative Entertainment, Los Angeles) on the /i/es/ page. |
| Phone (fax) | +1 310 858 8999 | Listed on the /i/es/ page as the fax number for Affirmative Entertainment, not a voice line. |

### Marc Clotet footer and representation contacts (Wayback Machine, 2017)

Source: marcclotet.com snapshot, 29 June 2017 (Wayback Machine), checked 2026-11-19.

The footer calls the site the official website of actor Marc Clotet and lists two domains: www.marc-clotet.com and www.marcclotet.com.

Representation listed on the site in 2017:

| Territory | Representative (as listed in 2017) |
| --- | --- |
| Spain | Joserra Cadiñanos (Madrid); info@joserracadinanos.es; www.joserracadinanos.es |
| Italy | Soli & associati s.r.l. (Rome); gianluca@solieassociati.it; www.solieassociati.it |
| USA | Affirmative Entertainment (Los Angeles); +1 310 858 3200; fax +1 310 858 8999 |

Note: these were read manually, because the Maltego Wayback transform was unavailable.

These listings are from 2017 and may be out of date.

![figure](screenshots/W2_01.png)

Figure 6: Footer of the marcclotet.com snapshot, 29 June 2017, showing the official-site statement and both domains.

## Limitations

- The Maltego Wayback Machine transform was not available, so the 2017 archive was read manually.
- The live marc-clotet.com and marcclotet.com sites could not be reached. The 2017 archive is the most recent evidence.
- Wikipedia's birthplace claim was not checked against primary sources. Wikipedia pages change over time, so dates should be re-checked before submission.
- Maltego results that could not be matched to verified pages were not used, including people with the same surname.

## Reflection on the tool

Maltego made the relationships visible quickly: a company, its founders and their websites appeared on one graph. Its weakness was matching, so I checked each result by hand. A graph is a map of leads, not evidence.

## Conclusion

The evidence supports a link between Aina and Marc Clotet through Funicular Films and a Barcelona base. Their personal sites could not be confirmed.

## Screenshots

![Maltego graph, Aina Clotet and Marc Clotet](screenshots/W2_03.png)

Figure 1: Maltego graph of Aina and Marc Clotet. Unverified Marc results are not used.

![Maltego graph, Funicular Films](screenshots/W2_04.png)

Figure 2: Maltego graph of Funicular Films, with the entities extracted from the About Us page.

![Aina Clotet contact page](screenshots/W2_05.png)

Figure 3: Aina Clotet contact page, checked 2026-11-19. The contact details it shows are listed in the Contact details section.

![Wayback Machine archive of marcclotet.com](screenshots/W2_02.png)

Figure 4: Archive of marcclotet.com, snapshot of 29 June 2017. The live site returned Not Found.

![Footer of the marcclotet.com snapshot](screenshots/W2_01.png)

Figure 5: Footer of the 2017 snapshot, showing the official-site statement and both domains.

![Live marcclotet.com returned Not Found](screenshots/W2_06.png)

Figure 6: Live marcclotet.com, checked 2026-11-19. Not Found at the homepage.

## Sources

- https://en.wikipedia.org/wiki/Aina_Clotet
- https://en.wikipedia.org/wiki/Marc_Clotet
- https://cinando.com/en/Company/funicular_films_252153/Detail
- https://funicularfilms.com/about-us/ and https://funicularfilms.com/team/
- https://web.archive.org/web/20170629172613/http://www.marcclotet.com/
