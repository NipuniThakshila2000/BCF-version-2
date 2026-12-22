"""Add the detailed content from the BCF LANKA reference site to generated pages."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent


def section(label, title, body, *, muted=False):
    tone = " muted" if muted else ""
    return (f'<section class="section-pad reference-section{tone}"><div class="container">'
            f'<span class="eyebrow"><i></i>{label}</span><h2>{title}</h2>{body}</div></section>')


def cards(items):
    return '<div class="reference-grid">' + ''.join(
        f'<article><h3>{title}</h3><p>{body}</p></article>' for title, body in items
    ) + '</div>'


home_extra = section(
    'Rooted in Sri Lanka', 'Local challenges. <em>Lasting opportunity.</em>',
    '<p class="lead">Our project development focus starts with Sri Lanka’s industrial waste streams and the energy needs of local industry.</p>'
    '<p>At Lindel Industrial Park, a proposed pyrolysis project received a conditional environmental recommendation dated September 2025. The recommendation does not establish commissioning or operating performance.</p>'
    '<a class="text-link" href="projects/index.html">Explore the project <span aria-hidden="true">↗</span></a>',
    muted=True,
) + section(
    'Progress through partnership', 'Bring your challenge. <em>Build the opportunity.</em>',
    '<p class="lead">We welcome conversations with waste generators, industrial fuel users, project partners, and prospective investors.</p>'
    '<p>A successful project starts with the right fit between feedstock, technology, and demand.</p>'
    '<a class="text-link" href="partnerships/index.html">Work with us <span aria-hidden="true">↗</span></a>',
)

about_extra = section(
    'Our cause & calling', 'Turn one problem into a solution for the other.',
    '<p class="lead">BCF LANKA (Private) Limited connects the challenge of waste pollution with the need for carbon-neutral energy.</p>'
    '<p>We recover and repurpose suitable carbon-containing waste into useful fuels and materials, giving discarded resources a productive place in industry. Our calling is prosperity and well-being for humanity and our planet. Environmental outcomes must be established for each project through assessment and measured performance.</p>'
    + cards([
        ('Start with the material', 'Understand the feedstock before choosing the process or promising an output.'),
        ('Design for the application', 'Connect product specifications and industry needs to the project design.'),
        ('Build through partnership', 'Bring together local knowledge, waste supply, equipment, and industrial demand.'),
    ]), muted=True,
) + '''<section class="about-leadership section-pad" aria-labelledby="about-leadership-title"><div class="container">
<div class="about-leadership-intro"><div><span class="eyebrow"><i></i>Leadership &amp; partners</span><h2 id="about-leadership-title">The people behind<br><em>the purpose.</em></h2></div><p>For corporate enquiries and partnership discussions, connect with BCF LANKA’s leadership team and partners.</p></div>
<div class="about-leaders">
<article class="about-leader"><img src="../assets/people/manju-haththotuwa.webp" alt="Manju Haththotuwa" width="199" height="200" loading="lazy"><div class="about-leader-detail"><h3>Manju Haththotuwa</h3><p>Founder &amp; Chairman</p><a href="mailto:manju@bcfco.net">manju@bcfco.net</a></div></article>
<article class="about-leader"><img src="../assets/people/aelian-gunawardene.webp" alt="Aelian Gunawardene" width="480" height="614" loading="lazy"><div class="about-leader-detail"><h3>Aelian Gunawardene</h3></div></article>
<article class="about-leader"><img src="../assets/people/richard-gunawardene.webp" alt="Richard Gunawardene" width="480" height="614" loading="lazy"><div class="about-leader-detail"><h3>Richard Gunawardene</h3></div></article>
<article class="about-leader"><img src="../assets/people/kirby-de-lanerolle.jpg" alt="Kirby de Lanerolle" width="1500" height="1920" loading="lazy"><div class="about-leader-detail"><h3>Kirby de Lanerolle</h3><p>Partner</p></div></article>
</div></div></section>'''

technology_extra = section(
    'The core principle', 'Suitable material + controlled heat + product recovery',
    '<p class="lead">The approach begins with a Material Recovery Facility (MRF) for sorting and preparation, followed by thermal conversion and product recovery for suitable feedstock.</p>',
) + section(
    'Explore the process', 'From preparation to recovery.',
    '<p>The five stages describe a typical pyrolysis process. The exact plant configuration depends on feedstock and project requirements.</p>'
    + cards([
        ('01 / Prepare the feedstock', 'Incoming materials are assessed, sorted, and prepared in an MRF. Unsuitable or problematic materials are removed before suitable feedstock enters pyrolysis.'),
        ('02 / Feed and heat', 'Prepared material enters an enclosed reactor through controlled feeding equipment. Heat is applied while limiting oxygen in the conversion zone.'),
        ('03 / Convert the material', 'Heat breaks down suitable material into vapours, non-condensable gases, and solid residue. Process conditions influence output characteristics.'),
        ('04 / Cool and condense', 'Vapours pass through cooling and condensation. Condensable fractions are recovered as pyrolysis oil for storage and quality assessment.'),
        ('05 / Recover and manage outputs', 'Gas may be used for process heating. Char is cooled and collected. Treatment, monitoring, and product testing are essential.'),
    ]), muted=True,
) + '''<section class="tech-system section-pad" aria-labelledby="tech-system-title"><div class="container">
<div class="tech-system-heading"><div><span class="eyebrow"><i></i>A connected system</span><h2 id="tech-system-title">Every stage has<br><em>a specific job.</em></h2></div><p>Feedstock handling, the reactor, condensation, gas treatment, and solid recovery operate as parts of a coordinated system.</p></div>
<figure class="tech-system-figure"><img src="../assets/technology.png" alt="Illustrative thermal conversion system with feedstock handling, reactor, and recovery equipment" loading="lazy"><figcaption>Continuous pyrolysis system · Illustrative equipment configuration</figcaption></figure>
<div class="tech-system-cards">
<article><span>01 / CONTROL</span><h3>Process monitoring</h3><p>Automated monitoring of temperature, pressure, and flow supports process control.</p></article>
<article><span>02 / RECOVERY</span><h3>Separate output streams</h3><p>Oil, gas, and solid outputs are collected through dedicated stages for further handling and assessment.</p></article>
<article><span>03 / TREATMENT</span><h3>Emissions management</h3><p>Gas treatment and monitoring are integral project requirements, alongside applicable environmental conditions.</p></article>
</div><p class="tech-equipment-note">Equipment selection, supply arrangements, and final specifications are project-specific.</p></div></section>''' + section(
    'A closer look', 'Understanding the details.',
    '<div class="reference-faq">'
    '<details><summary>Can all waste be processed?</summary><p>Feedstock suitability must be assessed. Suitable plastic streams require sorting and removal of problematic materials. Mixed industrial waste requires its own assessment.</p></details>'
    '<details><summary>What does the process produce?</summary><p>The primary output groups are pyrolysis oil, combustible gas, and char. Yield and quality vary with feedstock and operating conditions.</p></details>'
    '<details><summary>Does pyrolysis mean zero emissions?</summary><p>No. Heating, gas handling, and other operations require emissions treatment, monitoring, and compliance with applicable conditions.</p></details>'
    '<details><summary>Is the process self-powered?</summary><p>Recovered gas may be reused for heating. Startup energy and other inputs remain part of project design; net energy needs require project-specific assessment.</p></details>'
    '<details><summary>Are renewable diesel, SAF, or hydrogen current products?</summary><p>This site focuses on pyrolysis oil, gas, and char. Further conversion requires additional technology, product qualification, and confirmation of project scope.</p></details>'
    '</div>', muted=True,
)

products_extra = section(
    'Product assessment', 'Matching outputs to demand.',
    '<p class="lead">Output quality and volumes depend on feedstock composition and operating conditions. Product testing and industrial requirements determine each application.</p>'
    + cards([
        ('Pyrolysis oil', 'Potential use in suitable industrial boilers and furnaces. Assess composition, calorific value, contaminants, storage requirements, equipment compatibility, and end-user acceptance. Further refining is a separate technical and commercial decision.'),
        ('Recovered gas', 'Non-condensable gas may support reactor heating. Assess composition, heating value, process demand, treatment needs, and safe collection and operating controls.'),
        ('Recovered char', 'A possible solid fuel or material input subject to testing. Assess carbon content, ash, contaminants, handling, and suitability. Recovered char is not automatically equivalent to commercial carbon black.'),
    ])
    + '<p>For industrial customers, supply consistency and specifications matter as much as conversion. We welcome discussions about required volumes, fuel characteristics, testing, and potential offtake arrangements.</p>',
    muted=True,
)

projects_extra = '''<section class="project-proposal section-pad" id="lindel-proposal" aria-labelledby="project-proposal-title"><div class="container project-proposal-layout">
<div class="project-proposal-copy"><span class="eyebrow"><i></i>Sri Lanka / Lindel Industrial Park</span><h2 id="project-proposal-title">Resource recovery<br><em>for local industry.</em></h2><p class="lead">The September 2025 project proposal describes a planned continuous pyrolysis facility to convert suitable industrial and municipal waste into heating fuel and recovered solid material.</p><p>The proposal identifies Lindel Industrial Park and Kochchikade as planned locations. Current commissioning and operating status should be discussed directly with the BCF team.</p><a class="button" href="../contact/index.html">Discuss the Sri Lanka project <span aria-hidden="true">↗</span></a></div>
<aside class="project-proposal-facts" aria-label="Proposed project facts"><span class="eyebrow"><i></i>Proposed project</span><dl>
<div><dt>Design basis in the proposal</dt><dd>30 tonnes / day</dd><p>Proposed feedstock processing capacity</p></div>
<div><dt>Primary output focus</dt><dd>Heating fuel &amp; recovered char</dd><p>Subject to product testing and feedstock suitability</p></div>
<div><dt>Project approach</dt><dd>Continuous pyrolysis</dd><p>With preparation and product recovery stages</p></div>
</dl></aside></div></section>''' + section(
    'A documented milestone', 'Environmental recommendation.',
    '<p class="lead">30 September 2025 — conditional recommendation for the proposed Lindel project.</p>'
    '<p>The Central Environmental Authority’s letter records concurrence for an environmental recommendation for the proposed BCF LANKA pyrolysis project at Lanka Industrial Estate. It specifies conditions for noise, stack emissions, and monitoring facilities. This milestone does not establish commissioning or operating performance.</p>'
    + cards([
        ('Noise conditions', 'Subject to the conditions in the recommendation.'),
        ('Emissions limits', 'Stack emissions remain subject to specified limits.'),
        ('Monitoring requirements', 'Monitoring facilities are part of the conditions.'),
    ]), muted=True,
) + '''<section class="project-foundations section-pad" id="project-foundations" aria-labelledby="project-foundations-title"><div class="container">
<div class="project-foundations-heading"><div><span class="eyebrow"><i></i>How we develop a project</span><h2 id="project-foundations-title">Built on the<br><em>right foundations.</em></h2></div><p>Each location has its own waste profile, industrial requirements, and environmental context.</p></div>
<div class="project-foundations-grid">
<article><span class="project-step">01</span><h3>Understand the waste</h3><p>Assess composition, availability, collection arrangements, and preparation needs.</p></article>
<article><span class="project-step">02</span><h3>Define the market</h3><p>Identify product requirements and potential industrial applications or offtake partners.</p></article>
<article><span class="project-step">03</span><h3>Design the project</h3><p>Evaluate equipment, site requirements, utilities, operating inputs, and project economics.</p></article>
<article><span class="project-step">04</span><h3>Meet local requirements</h3><p>Address permissions, environmental conditions, and monitoring before implementation.</p></article>
</div></div></section>'''

partnerships_extra = section(
    'Partnership details', 'The right fit starts with the right information.',
    cards([
        ('Waste generators', 'For manufacturers, industrial parks, and waste managers: share feedstock composition, volumes, collection and preparation arrangements, plus site and environmental requirements.'),
        ('Industrial users', 'For recovered fuels or materials: share specifications, equipment compatibility, testing and quality expectations, and potential supply or offtake arrangements.'),
        ('Project partners & investors', 'For local project development: discuss location, waste availability, end markets, equipment configuration, feasibility, partnership structure, and implementation.'),
    ])
    + '<p>Tell us who you are, where you operate, and what you want to explore. If available, include waste volumes, material types, or industrial requirements.</p>',
    muted=True,
)

privacy_body = '''<h2>Using this website</h2><p>You can browse without an account. The site asks for personal information only when you choose to make an enquiry or contact BCF LANKA.</p>
<h2>Making an enquiry</h2><p>The contact form prepares an email in your browser using your name, email address, organisation, topic and message. It does not submit this information to a website database or online form service. You choose whether to send the draft in your email application.</p><p>When sent, the message passes through your email provider and the recipient’s email service, then becomes available to BCF LANKA for a reply. Include only information needed for the conversation. Avoid confidential business records, identity documents and sensitive personal information in an initial enquiry.</p>
<h2>Cookies and browser storage</h2><p>This website’s application code does not set analytics or advertising cookies, use tracking pixels, or store enquiry details in local storage. Information typed in the form stays on the current page until navigation; your browser may independently offer autofill or retain form state. “Copy enquiry” places the prepared text on your clipboard only when selected.</p>
<h2>Website hosting and external services</h2><p>The hosting provider may process standard request information, such as IP address, requested URL and browser information, to deliver and secure the site. This site also requests typefaces from Google Fonts. Provider practices depend on their policies and the hosting configuration.</p>
<h2>Questions about your information</h2><p>For access, correction, deletion, or questions about an enquiry you sent, email <a href="mailto:info@bcflanka.com">info@bcflanka.com</a>. Do not send sensitive information to verify a request without an agreed method. Company-wide retention arrangements and legal requirements should be confirmed directly with BCF LANKA.</p>'''


def update_page(route, extra):
    path = ROOT / route / 'index.html' if route else ROOT / 'index.html'
    html = path.read_text(encoding='utf-8')
    marker = '<section class="cta-band">'
    if extra and marker not in html:
        raise ValueError(f'Missing CTA on {path}')
    if extra:
        html = html.replace(marker, extra + marker, 1)
    html = html.replace('BCF LANKA. All rights reserved.', 'BCF LANKA (Private) Limited. All rights reserved.')
    html = html.replace('<p>Sri Lanka</p></div></div><div class="container footer-bottom">', '<p>Colombo, Sri Lanka</p></div></div><div class="container footer-bottom">')
    if route == '':
        html = html.replace('Waste has<br><em>another life.</em>', 'A new purpose<br><em>for waste.</em>')
        html = html.replace('We’re working to recover useful resources from non-recyclable waste and help shape a cleaner, more circular future for Sri Lanka.', 'Our cause is to address waste pollution and the shortage of carbon-neutral energy. We give waste a productive purpose, aiming to create prosperity and well-being for people and our planet.')
        html = html.replace('Three recovered fractions, each with a potential role beyond its first life as waste.', 'Output quality and volumes depend on feedstock composition and operating conditions. Each project starts with understanding both.')
        html = html.replace('Pyrolysis uses heat in an oxygen-limited environment to break suitable materials down into gas, condensable liquids and a carbon-rich solid fraction.', 'Our approach begins with sorting and preparation in a Material Recovery Facility (MRF). Suitable feedstock then enters a separate oxygen-limited pyrolysis process to recover oil, gas, and solid material.')
        html = html.replace('Exploring how resource recovery could connect suitable waste streams with useful fuels and materials in an industrial setting.', 'A proposed pyrolysis project with an environmental recommendation dated September 2025, subject to specified conditions. Current operating status should be confirmed with BCF LANKA.')
    elif route == 'technology':
        # The fuller five-stage explanation above supersedes the older summary.
        heading = html.index('<h2>Four connected stages.</h2>')
        start = html.rfind('<section', 0, heading)
        end = html.index('</section>', heading) + len('</section>')
        html = html[:start] + html[end:]
    elif route == 'about':
        heading = html.index('Leadership &amp; dialogue') if 'Leadership &amp; dialogue' in html else html.index('Leadership & dialogue')
        start = html.rfind('<section', 0, heading)
        end = html.index('</section>', heading) + len('</section>')
        html = html[:start] + html[end:]
    elif route == 'privacy':
        start = html.index('<div class="container legal-copy">') + len('<div class="container legal-copy">')
        end = html.index('</div></section>', start)
        html = html[:start] + privacy_body + html[end:]
    path.write_text(html, encoding='utf-8')


def apply():
    for route, extra in [('', home_extra), ('about', about_extra), ('technology', technology_extra),
                         ('products', products_extra), ('projects', projects_extra),
                         ('partnerships', partnerships_extra), ('contact', ''), ('privacy', '')]:
        update_page(route, extra)


if __name__ == '__main__':
    apply()
