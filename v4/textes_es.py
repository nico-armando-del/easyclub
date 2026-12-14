"""Les phrases du site v4 en espagnol d'Espagne (tutoiement, clubs en Espagne).

Pas de Pass'Sport, pas de licences à la française, pas de chèques : ces morceaux sont
remplacés (STRUCTURE) ou dits autrement. « plataforma », jamais « software ».
Vocabulaire : junta directiva, socios, cuota, plazos, recordatorio, justificantes, temporada, móvil.
"""

# Écrits pareil dans les deux langues
IDENTIQUES = {
    'OnCluby', 'OnCluby · Accueil', 'Mini', 'Pro', 'Pro Max IA', 'Cluby', '© 2026 OnCluby', '×', '→', 'WhatsApp', 'Karim Benali', 'Hugo', 'Judo', 'Lina',
    'https://chat.whatsapp.com/M13', '48 h', 'S', 'M', 'L', 'XL', 'Rugby', 'A', 'B', 'C', 'D', 'E', 'F', 'G',
    'LM', 'CB', 'EP', 'JA', 'AP', 'AC', 'AG', 'AR', 'Mar 1', 'Lina',
}

TEXTES = {
    # --- en-tête et pied de page
    'OnCluby, accueil': 'OnCluby, inicio',
    'Fonctionnalités': 'Funcionalidades', 'Inscrire': 'Inscribir', 'La famille s’inscrit seule, en ligne': 'La familia se inscribe sola, en línea',
    'Encaisser': 'Cobrar', 'Cotisations en une ou plusieurs fois': 'Cuotas en uno o varios plazos',
    'Organiser': 'Organizar', 'Saison, équipes, planning, convocations': 'Temporada, equipos, horarios, convocatorias',
    'Communiquer': 'Comunicar', 'Messages, site du club, Cluby': 'Mensajes, web del club, Cluby',
    'Vendre': 'Vender', 'Boutique, comptoir, événements': 'Tienda, mostrador, eventos',
    'Piloter': 'Gestionar', 'Suivi, exports, licences': 'Seguimiento, exportaciones, archivos',
    'Pour qui': 'Para quién', 'Clubs de sport': 'Clubes deportivos', 'Du foot au judo, 116 activités': 'Del fútbol al judo, 116 deportes',
    'Musique, théâtre et loisirs': 'Música, teatro y ocio', 'Écoles, chorales, MJC': 'Escuelas, coros, casas de cultura',
    'Votre rôle au club': 'Tu papel en el club', 'Président, trésorier, coach, parent': 'Presidencia, tesorería, entrenadores, familias',
    'Ressources': 'Recursos', 'Guides pratiques': 'Guías prácticas', 'Créer l’association, trésorerie, AG, Pass’Sport': 'Inscripciones, temporada, tesorería',
    'Articles': 'Artículos', 'Le quotidien du bureau bénévole': 'El día a día de la junta directiva',
    'Comparatifs': 'Comparativas', 'Face à un tableur Excel': 'Frente a una hoja de Excel',
    'Calculateur du temps gagné': 'Calculadora del tiempo ganado', 'Une estimation pour votre club': 'Una estimación para tu club',
    'Formules': 'Planes', 'Se connecter': 'Iniciar sesión', 'Demander une démo': 'Solicitar una demo',
    'Ouvrir le menu': 'Abrir el menú', 'Menu mobile': 'Menú móvil',
    'Moins de paperasse.': 'Menos papeleo.', 'Plus de moments.': 'Más momentos.',
    'La plateforme de gestion des clubs et associations, sportives ou artistiques.': 'La plataforma de gestión de los clubes y las asociaciones, deportivas o artísticas.',
    'Produit': 'Producto', 'Site du club': 'Web del club', 'Comparatifs et outils': 'Comparativas y herramientas', 'Musique et théâtre': 'Música y teatro',
    'Votre rôle': 'Tu papel', 'Contact': 'Contacto', 'Transmettre à mon club': 'Recomendar a mi club', 'Mentions légales': 'Aviso legal',
    'Conditions générales': 'Condiciones generales', 'Confidentialité': 'Privacidad', 'Crédits photos': 'Créditos de las fotos', 'Mesure d’audience': 'Medición de audiencia', 'Fermer': 'Cerrar',

    'Prénom': 'Nombre',

    # --- accueil
    'OnCluby est la plateforme de gestion des clubs et associations, sportives ou artistiques : inscriptions, paiements, planning, messages aux familles et site du club.':
        'OnCluby es la plataforma de gestión de los clubes y las asociaciones: inscripciones, pagos, horarios, mensajes a las familias y web del club.',
    'La plateforme qui gère': 'La plataforma que gestiona', 'votre club.': 'tu club.',
    'Inscriptions, cotisations, planning, messages aux familles et site du club, dans un seul outil en ligne. Pour les clubs de sport et les associations artistiques. Rien à installer.':
        'Inscripciones, cuotas, horarios, mensajes a las familias y web del club, en una sola herramienta en línea. Para los clubes deportivos y las asociaciones artísticas. Sin instalar nada.',
    'Cluby, l’assistant d’OnCluby': 'Cluby, el asistente de OnCluby', 'Discussion avec Cluby': 'Conversación con Cluby', 'Demandes toutes prêtes': 'Preguntas ya preparadas',
    'Je souhaite gagner du temps sur la gestion des inscriptions': 'Quiero ganar tiempo con las inscripciones',
    'Je veux pouvoir proposer des paiements en 3 à 10 fois': 'Quiero ofrecer el pago en 3 a 10 plazos',
    'Je veux pouvoir gérer ma boutique en ligne': 'Quiero gestionar la tienda en línea del club',
    'Votre message': 'Tu mensaje', 'Qu’est-ce qui vous prend le plus de temps au club ?': '¿Qué te quita más tiempo en el club?', 'Qu’est-ce qui vous pèse ?': '¿Qué te pesa más?',
    'Envoyer': 'Enviar', 'Comment ça marche ?': '¿Cómo funciona?', 'Activités accueillies': 'Actividades', 'Fait pour': 'Hecho para',
    'Football': 'Fútbol', 'Volley': 'Voleibol', 'Danse': 'Danza', 'Basket': 'Baloncesto', 'École de musique': 'Escuela de música', 'Handball': 'Balonmano', 'Tennis': 'Tenis',
    'Théâtre': 'Teatro', 'Natation': 'Natación', 'Chorale': 'Coro', 'Escalade': 'Escalada', 'Gymnastique': 'Gimnasia',
    'Tout ce qu’il faut': 'Todo lo que necesita', 'pour votre club.': 'tu club.',
    'Les écrans d’OnCluby, tels que le bureau les utilise. Choisissez un module.': 'Las pantallas de OnCluby, tal como las usa la junta directiva. Elige un módulo.',
    'Les modules d’OnCluby': 'Los módulos de OnCluby', 'Inscriptions': 'Inscripciones', 'Adhérents': 'Socios', 'Cotisations et paiements': 'Cuotas y pagos',
    'Coachs': 'Entrenadores', 'Planning': 'Horarios', 'Liste d’attente': 'Lista de espera', 'Statistiques': 'Estadísticas',
    'Les inscriptions en ligne': 'Las inscripciones en línea',
    'Un lien, un seul formulaire pour toute la famille, et le dossier arrive complet au bureau.': 'Un enlace, un solo formulario para toda la familia, y el expediente llega completo a la junta directiva.',
    'Frères et sœurs dans le même dossier': 'Hermanos en el mismo expediente',
    'Le montant se calcule à chaque choix, réductions comprises': 'El importe se calcula con cada elección, descuentos incluidos',
    'Pièces déposées en photo depuis le téléphone': 'Justificantes subidos en foto desde el móvil', 'En savoir plus': 'Más información',
    'Le fichier des adhérents,': 'El fichero de socios,', 'toujours à jour.': 'siempre al día.',
    'Chaque adhérent a sa fiche : son équipe, son dossier, ses paiements. Fini le tableur qui circule par mail.':
        'Cada socio tiene su ficha: su equipo, su expediente, sus pagos. Se acabó la hoja de cálculo que va de correo en correo.',
    'Vos tableurs repris à l’import': 'Tus hojas de cálculo, importadas', 'Les anciens reconnus à la réinscription': 'Los antiguos socios, reconocidos al renovar',
    'Une recherche, et la fiche s’ouvre': 'Una búsqueda, y la ficha se abre',
    'Les cotisations encaissées,': 'Las cuotas cobradas,', 'sans courir après.': 'sin ir detrás de nadie.',
    'Carte, chèque ou espèces, en une ou plusieurs fois, aux dates fixées par le club. Chaque euro dû reste visible.':
        'Tarjeta, transferencia o efectivo, en uno o varios plazos, en las fechas que fija el club. Cada euro pendiente queda a la vista.',
    'Paiement en 1 à 10 fois': 'Pago en 1 a 10 plazos', 'Pass’Sport et aides déduits à l’inscription': 'Descuentos por hermanos, aplicados solos',
    'Relance des retards en un clic': 'Recordatorio de los pagos atrasados con un clic',
    'Vos familles sont sur WhatsApp.': 'Tus familias están en WhatsApp.', 'OnCluby aussi.': 'OnCluby también.',
    'Le lien du groupe de chaque équipe est rangé dans le club, et la convocation est prête à coller dans le groupe.':
        'El enlace del grupo de cada equipo está guardado en el club, y la convocatoria queda lista para pegarla en el grupo.',
    'Le groupe de chaque équipe, à portée de main': 'El grupo de cada equipo, a mano', 'Le message de convocation prêt à partager': 'El mensaje de convocatoria, listo para compartir',
    'Les familles répondent présent ou absent, sans compte': 'Las familias responden si vienen o no, sin cuenta',
    'L’espace des coachs,': 'El espacio de los entrenadores,', 'sur leur téléphone.': 'en su móvil.',
    'Chaque coach voit son équipe, fait l’appel et prépare le match, avec un code donné par le bureau.':
        'Cada entrenador ve su equipo, pasa lista y prepara el partido, con un código que le da la junta directiva.',
    'L’appel en deux touches, sans compte': 'Pasar lista en dos toques, sin cuenta', 'Convocations et compo du match': 'Convocatorias y alineación del partido',
    'Chaque coach ne voit que ses équipes': 'Cada entrenador solo ve sus equipos',
    'Créneaux, salles et terrains,': 'Horarios, salas y campos,', 'sans conflit.': 'sin choques.',
    'La semaine de chaque salle sur un seul écran. Un déplacement qui heurte un autre créneau est signalé avant d’être confirmé.':
        'La semana de cada sala en una sola pantalla. Un cambio que choca con otro horario se avisa antes de confirmarlo.',
    'La semaine de chaque salle et de chaque terrain': 'La semana de cada sala y de cada campo', 'Un conflit se voit avant d’être confirmé': 'Un choque se ve antes de confirmarlo',
    'Le planning part aux familles quand vous le décidez': 'Los horarios llegan a las familias cuando tú lo decides',
    'La liste d’attente': 'La lista de espera', 'se gère seule.': 'se ordena sola.',
    'Quand une place se libère, elle est proposée au suivant de la file. La famille accepte ou cède depuis son dossier.':
        'Cuando se libera una plaza, se propone al siguiente de la cola. La familia acepta o cede desde su expediente.',
    'Le rang suit la date d’arrivée': 'El orden sigue la fecha de llegada', '48 heures pour accepter la place': '48 horas para aceptar la plaza',
    'Rien n’est facturé avant que la famille accepte': 'No se cobra nada hasta que la familia acepta',
    'Les chiffres du club,': 'Las cifras del club,', 'prêts quand il faut.': 'listas cuando hacen falta.',
    'Ce qui est encaissé, ce qui reste à venir, les effectifs par équipe : de quoi préparer l’assemblée générale sans tableur.':
        'Lo cobrado, lo que falta por llegar, los jugadores por equipo: todo para preparar la asamblea general sin hoja de cálculo.',
    'Encaissé, à venir, en retard': 'Cobrado, pendiente, atrasado', 'Effectifs par équipe et places libres': 'Jugadores por equipo y plazas libres',
    'Exports comptables et liste des licences': 'Exportaciones contables y listados',
    'Ce que fait OnCluby': 'Lo que hace OnCluby',
    'La famille s’inscrit seule.': 'La familia se inscribe sola.', 'Le bureau ne ressaisit rien.': 'La junta no vuelve a copiar nada.',
    'Un lien, un formulaire pour toute la famille, et le montant qui se calcule à chaque choix. Les pièces se déposent en photo.':
        'Un enlace, un formulario para toda la familia, y el importe se calcula con cada elección. Los justificantes se suben en foto.',
    'Liste d’attente et séances d’essai comprises': 'Lista de espera y sesiones de prueba',
    'L’argent rentre.': 'El dinero entra.', 'Chaque euro dû reste visible.': 'Cada euro pendiente queda a la vista.',
    'Carte, chèque ou espèces, en une ou plusieurs fois, aux dates fixées par le club. Une famille en retard se relance en un clic.':
        'Tarjeta, transferencia o efectivo, en uno o varios plazos, en las fechas que fija el club. A una familia con retraso se le avisa con un clic.',
    'Paiement en 1 à 10 fois, aux dates du club': 'Pago en 1 a 10 plazos, en las fechas del club', 'Pass’Sport et aides déduits': 'Descuentos por hermanos aplicados',
    'Réglé à la façon': 'Ajustado a la manera', 'de votre club.': 'de tu club.',
    'Activités, équipes par année de naissance, tarifs, réductions, dates de paiement et couleurs : on règle tout avec vous au démarrage.':
        'Actividades, equipos por año de nacimiento, precios, descuentos, fechas de pago y colores: lo ajustamos todo contigo al empezar.',
    'Vos fichiers d’adhérents repris tels quels': 'Tus ficheros de socios, importados tal cual', 'Saison suivante préparée sans tout refaire': 'La temporada siguiente, sin rehacerlo todo',
    'Les anciens réinscrits en priorité': 'Los antiguos socios renuevan primero',
    'Les coachs ont leur espace.': 'Los entrenadores tienen su espacio.', 'Sans compte à créer.': 'Sin crear ninguna cuenta.',
    'L’appel, les convocations et la compo du match se font depuis le bord du terrain, avec un code donné par le bureau.':
        'La lista, las convocatorias y la alineación se hacen a pie de campo, con un código que da la junta directiva.',
    'Appel en deux touches, sur le téléphone': 'Pasar lista en dos toques, desde el móvil', 'Les familles répondent présent ou absent': 'Las familias responden si vienen o no',
    'Compo du match, chaque joueur à son poste': 'Alineación del partido, cada jugador en su puesto', 'Une coach parle à ses jeunes joueuses': 'Una entrenadora habla con sus jugadoras',
    'Le site du club,': 'La web del club,', 'déjà prêt.': 'ya lista.',
    'Choisissez votre activité : OnCluby crée votre site, à vos couleurs, branché sur les inscriptions, les équipes et la boutique.':
        'Elige tu actividad: OnCluby crea tu web, con tus colores, conectada a las inscripciones, los equipos y la tienda.',
    'Types de club': 'Tipos de club', 'Club de volley': 'Club de voleibol', 'Club de foot': 'Club de fútbol', 'École de danse': 'Escuela de danza', 'Club de judo': 'Club de judo',
    'Club de natation': 'Club de natación', 'volley-club-demo.oncluby.com': 'club-voleibol-demo.oncluby.com', 'Site prêt': 'Web lista', 'VC': 'CV', 'Volley Club Démo': 'Club Voleibol Demo',
    'Le club': 'El club', 'Équipes': 'Equipos', 'Agenda': 'Agenda', 'Boutique': 'Tienda', 'S’inscrire': 'Inscribirse',
    'Saison 2026 · 2027 · inscriptions ouvertes': '2026-2027 · inscripciones abiertas', 'Servir.': 'Sacar.', 'Gagner.': 'Ganar.',
    'Du baby volley aux seniors, onze équipes vous attendent.': 'Del minivoley al sénior, once equipos te esperan.', 'S’inscrire en ligne': 'Inscribirse en línea',
    'Voir les équipes': 'Ver los equipos', 'Inscriptions 2026 · 2027': 'Inscripciones 2026 · 2027', '186 inscrits': '186 inscritos', '14 places encore libres': '14 plazas libres',
    'Prochain rendez-vous': 'Próxima cita', 'déc.': 'dic.', 'Seniors R2 à domicile': 'Sénior en casa', 'Samedi, 20 h, gymnase du club': 'Sábado, 20:00, pabellón del club',
    'Nos équipes': 'Nuestros equipos', 'Baby volley': 'Minivoley', 'M13': 'Infantil', 'M15': 'Cadete', 'M18': 'Juvenil', 'Seniors': 'Sénior', 'Loisirs': 'Ocio',
    'Boutique du club': 'Tienda del club', 'Maillot': 'Camiseta', '35 €': '35 €', 'Sweat': 'Sudadera', 'Inscription · 2026 · 2027': 'Inscripción · 2026 · 2027', 'Adhérent': 'Socio',
    'Léa Martin': 'Lucía Martín', 'Équipe': 'Equipo', 'Paiement': 'Pago', 'En 3 fois': 'En 3 plazos', 'Valider l’inscription': 'Confirmar',
    'Clubs de démonstration. Votre site est réglé avec vous, à vos couleurs et avec vos photos.': 'Clubes de demostración. Tu web se prepara contigo, con tus colores y tus fotos.',
    'Le bureau travaille': 'La junta trabaja', 'comme il aime.': 'a su manera.',
    'Un assistant qui prépare, des documents rangés, un site qui se publie d’un clic.': 'Un asistente que prepara, documentos ordenados, una web que se publica con un clic.',
    'Demandez à Cluby.': 'Pídeselo a Cluby.', 'Il prépare, vous confirmez.': 'Él prepara, tú confirmas.',
    'Une phrase suffit : Cluby prépare la relance, le message ou le tableau. Rien ne part sans votre clic.': 'Basta una frase: Cluby prepara el recordatorio, el mensaje o la tabla. Nada sale sin tu clic.',
    'Chaque pièce,': 'Cada justificante,', 'au bon endroit.': 'en su sitio.',
    'Certificats, photos d’identité, attestations : les familles les déposent en photo, vous contrôlez, et ce qui manque se relance seul.':
        'Certificados, fotos, autorizaciones: las familias los suben en foto, tú los revisas, y lo que falta se reclama con un clic.',
    'Le site se publie': 'La web se publica', 'd’un clic.': 'con un clic.',
    'Il se modifie en cliquant dessus. Activez ce que vous voulez montrer : inscriptions, boutique, équipes, événements.':
        'Se modifica haciendo clic encima. Activa lo que quieras mostrar: inscripciones, tienda, equipos, eventos.',
    'Et tout le reste.': 'Y todo lo demás.', 'Précédent': 'Anterior', 'Suivant': 'Siguiente',
    'La place libérée, proposée au suivant de la file.': 'La plaza libre, propuesta al siguiente de la cola.',
    'Séances d’essai': 'Sesiones de prueba', 'Les nouveaux réservent seuls, vous savez qui vient.': 'Los nuevos reservan solos, tú sabes quién viene.',
    'Réinscriptions': 'Renovaciones', 'Les anciens d’abord, leur place gardée.': 'Los antiguos primero, con su plaza guardada.',
    'Aides déduites': 'Descuentos', 'Pass’Sport déduit à l’inscription, son code au dossier.': 'Los descuentos por hermanos se aplican solos en la inscripción.',
    'Compo du match': 'Alineación', 'Un geste, et le joueur est à son poste.': 'Un gesto, y el jugador está en su puesto.',
    'Exports comptables': 'Exportaciones contables', 'Comptabilité, inscriptions et licences en tableur.': 'Cobros e inscripciones, en hoja de cálculo.',
    'Reprise des fichiers': 'Importación de archivos', 'Vos tableurs repris, vos anciens reconnus.': 'Tus hojas de cálculo importadas, tus antiguos socios reconocidos.',
    'Les rôles': 'Los papeles', 'Tout le club participe.': 'Todo el club participa.', 'Le bureau garde la main.': 'La junta lleva el control.',
    'Les coachs, le trésorier et les familles voient ce qui les concerne. Chaque envoi passe par le bureau.':
        'Los entrenadores, la tesorería y las familias ven lo que les toca. Cada envío pasa por la junta directiva.',
    'Voir les formules': 'Ver los planes', 'Un bénévole du bureau devant son ordinateur': 'Un voluntario de la junta delante de su ordenador',
    'Paiements par Stripe': 'Pagos con Stripe', 'Santé gardée par la famille': 'La salud, con la familia', 'Français et espagnol': 'Español y francés', 'Rien ne part sans vous': 'Nada sale sin ti',
    'Les données des familles,': 'Los datos de las familias,', 'entre de bonnes mains.': 'en buenas manos.',
    'La carte bancaire n’est jamais vue ni gardée par OnCluby. Les réponses au questionnaire de santé restent sur le téléphone de la famille. Et rien n’est envoyé sans un clic du bureau.':
        'OnCluby nunca ve ni guarda la tarjeta bancaria. Las respuestas del cuestionario de salud se quedan en el móvil de la familia. Y nada se envía sin un clic de la junta.',
    'Trois formules,': 'Tres planes,', 'une seule plateforme.': 'una sola plataforma.',
    'Choisissez ce que votre club ouvre. On en parle ensemble en démo.': 'Elige lo que abre tu club. Lo hablamos juntos en la demo.',
    'L’essentiel pour faire la rentrée en ligne, encaisser et écrire aux familles.': 'Lo esencial para empezar la temporada en línea, cobrar y escribir a las familias.',
    'Inscriptions et paiements en ligne': 'Inscripciones y pagos en línea', 'Pièces justificatives et relances': 'Justificantes y recordatorios',
    'Messages par e-mail et WhatsApp': 'Mensajes por correo y WhatsApp', 'Saison suivante et réinscriptions': 'Temporada siguiente y renovaciones', 'Ce que Mini ouvre': 'Lo que abre Mini',
    'Pour organiser le terrain : coachs, salles, effectifs et événements, avec le site du club.': 'Para organizar el terreno de juego: entrenadores, salas, plantillas y eventos, con la web del club.',
    'Tout Mini': 'Todo Mini', 'Coachs, salles, terrains et effectifs': 'Entrenadores, salas, campos y plantillas', 'Événements et liste d’attente': 'Eventos y lista de espera',
    'Le site du club': 'La web del club', 'Ce que Pro ouvre': 'Lo que abre Pro',
    'Pour vendre, modifier votre site et travailler avec Cluby, l’IA du bureau.': 'Para vender, modificar tu web y trabajar con Cluby, la IA de la junta.',
    'Tout Pro': 'Todo Pro', 'Cluby et le site modifiable': 'Cluby y la web modificable', 'Pièces lues par l’IA, bon ou mauvais payeur': 'Justificantes leídos por la IA, buen o mal pagador',
    'Boutique en ligne et au comptoir': 'Tienda en línea y en el mostrador', 'Ce que Pro Max IA ouvre': 'Lo que abre Pro Max IA',
    'Vos questions': 'Tus preguntas', 'Une autre question ? Posez-la à Cluby, juste en dessous.': '¿Otra pregunta? Pregúntale a Cluby, justo debajo.',
    'OnCluby, c’est quoi exactement ?': '¿Qué es OnCluby exactamente?',
    'Une plateforme en ligne pour gérer un club ou une association : le bureau l’ouvre dans son navigateur, les coachs et les familles passent par des liens. Rien à installer.':
        'Una plataforma en línea para gestionar un club o una asociación: la junta la abre en su navegador, los entrenadores y las familias entran con enlaces. Sin instalar nada.',
    'Quelle formule choisir ?': '¿Qué plan elegir?',
    'Mini pour faire la rentrée en ligne, encaisser et écrire aux familles, Pro pour organiser le terrain (coachs, salles, effectifs, événements) et avoir le site du club, Pro Max IA pour vendre, modifier votre site et travailler avec Cluby. On la choisit ensemble en démo.':
        'Mini para empezar la temporada en línea, cobrar y escribir a las familias; Pro para organizar el terreno de juego (entrenadores, salas, plantillas, eventos) y tener la web del club; Pro Max IA para vender, modificar tu web y trabajar con Cluby. Lo elegimos juntos en la demo.',
    'Est-ce adapté à mon sport ou à mon activité ?': '¿Sirve para mi deporte o mi actividad?',
    'OnCluby sert les clubs et associations qui accueillent des adhérents : sports collectifs, individuels, danse, arts martiaux, musique, théâtre… Les activités, les équipes et les tarifs se règlent pour chaque club.':
        'OnCluby sirve a los clubes y asociaciones que tienen socios: deportes de equipo e individuales, danza, artes marciales, música, teatro… Las actividades, los equipos y los precios se ajustan para cada club.',
    'Les familles doivent-elles installer une application ?': '¿Las familias tienen que instalar una aplicación?', 'Non. Tout passe par des liens, depuis le téléphone ou l’ordinateur.': 'No. Todo va con enlaces, desde el móvil o el ordenador.',
    'Peut-on reprendre nos fichiers actuels ?': '¿Se pueden recuperar nuestros archivos actuales?',
    'Oui. La liste des adhérents s’importe, et les impayés des saisons passées peuvent être repris.': 'Sí. La lista de socios se importa, y los impagos de temporadas anteriores también se pueden recuperar.',
    'L’assistant Cluby agit-il tout seul ?': '¿El asistente Cluby actúa solo?', 'Non. Cluby propose et le bureau confirme. Rien ne s’applique sans un clic de votre part.': 'No. Cluby propone y la junta confirma. Nada se aplica sin un clic tuyo.',
    'Le site du club est-il compris ?': '¿La web del club está incluida?',
    'Oui, avec les formules Pro et Pro Max IA : un site à vos couleurs, branché sur les inscriptions et les équipes. Avec Pro Max IA, vous le modifiez avec Cluby.':
        'Sí, con los planes Pro y Pro Max IA: una web con tus colores, conectada a las inscripciones y los equipos. Con Pro Max IA, la modificas con Cluby.',
    'OnCluby existe-t-il en espagnol ?': '¿OnCluby está en español?', 'Oui. La plateforme et les pages des familles parlent français et espagnol.': 'Sí. La plataforma y las páginas de las familias están en español y en francés.',
    'Une question ?': '¿Una pregunta?', 'Cluby vous répond.': 'Cluby te responde.', 'Combien coûte OnCluby pour notre club ?': '¿Cuánto cuesta OnCluby para nuestro club?',
    'Je voudrais être rappelé pour une démo': 'Quiero que me llamen para una demo', 'Posez votre question à Cluby': 'Hazle tu pregunta a Cluby', 'Votre question': 'Tu pregunta',

    # --- titres d'onglet et descriptions (remplacés par tetes.json à la mise en ligne)
    'OnCluby · Fonctionnalités': 'OnCluby · Funcionalidades', 'OnCluby · Formules': 'OnCluby · Planes', 'OnCluby · Pour qui': 'OnCluby · Para quién', 'OnCluby · Ressources': 'OnCluby · Recursos',
    'Les 22 fonctionnalités d’OnCluby, la plateforme de gestion des clubs et associations, en six familles : inscrire, encaisser, organiser, communiquer, vendre, piloter.': 'Las funcionalidades de OnCluby, en seis bloques.',
    'Les trois formules d’OnCluby, la plateforme de gestion des clubs et associations : Mini, Pro et Pro Max IA, et ce que chacune ouvre.': 'Los tres planes de OnCluby: Mini, Pro y Pro Max IA, y lo que abre cada uno.',
    'OnCluby, la plateforme de gestion pour les clubs de sport et les associations artistiques : 116 sports, musique, théâtre, MJC, et chaque rôle du club.': 'OnCluby para los clubes deportivos y las asociaciones artísticas.',
    'Guides pratiques, articles et outils pour le bureau bénévole d’un club ou d’une association : inscriptions, cotisations, trésorerie, assemblée générale.': 'Guías, artículos y herramientas para la junta directiva.',

    # --- fonctionnalités
    'Tout ce que fait la plateforme,': 'Todo lo que hace la plataforma,', 'famille par famille.': 'bloque por bloque.',
    '22 fonctionnalités en six familles, de l’inscription aux exports comptables. Chacune remplace une tâche que le bureau faisait à la main.':
        'Más de veinte funcionalidades en seis bloques, de la inscripción a las exportaciones contables. Cada una sustituye una tarea que la junta hacía a mano.',
    'Les six familles': 'Los seis bloques', 'Les fonctionnalités': 'Las funcionalidades', 'Inscrire.': 'Inscribir.',
    'Inscription en ligne': 'Inscripción en línea', 'Un seul formulaire pour toute la famille, le montant se calcule à chaque choix.': 'Un solo formulario para toda la familia, el importe se calcula con cada elección.',
    'Pièces justificatives': 'Justificantes', 'Déposées en photo, contrôlées, relancées en un clic.': 'Subidos en foto, revisados, reclamados con un clic.',
    'Réinscriptions prioritaires': 'Renovaciones prioritarias', 'Encaisser.': 'Cobrar.', 'Paiement en ligne': 'Pago en línea',
    'La cotisation payée par carte, dès l’inscription, chez Stripe.': 'La cuota pagada con tarjeta, al inscribirse, con Stripe.',
    'Relance d’un clic': 'Recordatorio con un clic', 'Le message est prêt, mot pour mot. Rien ne part sans vous.': 'El mensaje está listo, palabra por palabra. Nada sale sin ti.',
    'Organiser.': 'Organizar.', 'La saison sans tout refaire.': 'La temporada sin rehacerlo todo.', 'Saison suivante': 'Temporada siguiente',
    'La rentrée préparée à partir de la saison qui se termine.': 'El inicio de temporada, preparado a partir de la que termina.',
    'Espace encadrant': 'Espacio del entrenador', 'L’appel depuis son téléphone, sans compte.': 'Pasar lista desde el móvil, sin cuenta.',
    'Convocations en ligne': 'Convocatorias en línea', 'Les familles répondent présent ou absent, sans compte.': 'Las familias responden si vienen o no, sin cuenta.',
    'Communiquer.': 'Comunicar.', 'Le bon message aux bonnes familles.': 'El mensaje adecuado a las familias adecuadas.', 'Messages aux familles': 'Mensajes a las familias',
    'Par équipe, par cours ou à tout le club, depuis un brouillon.': 'Por equipo, por clase o a todo el club, a partir de un borrador.',
    'Site de l’association': 'Web de la asociación', 'À vos couleurs, mis à jour sans prestataire.': 'Con tus colores, al día sin proveedor.',
    'Assistant Cluby': 'Asistente Cluby', 'Vous demandez en une phrase, il prépare. Vous confirmez.': 'Lo pides en una frase y él lo prepara. Tú confirmas.',
    'Vendre.': 'Vender.', 'Sans cagnotte à part.': 'Sin bote aparte.', 'Boutique en ligne': 'Tienda en línea',
    'Maillots et équipements commandés en ligne, retrait au club.': 'Camisetas y equipaciones pedidas en línea, recogida en el club.',
    'Vente au comptoir': 'Venta en el mostrador', 'Un maillot vendu au stand, le stock suit en ligne.': 'Una camiseta vendida en el puesto, y el stock se actualiza en línea.',
    'Événements et stages': 'Eventos y campus', 'Les places se réservent et se paient en ligne.': 'Las plazas se reservan y se pagan en línea.',
    'Piloter.': 'Gestionar.', 'Les chiffres prêts quand il faut.': 'Las cifras listas cuando hacen falta.', 'Suivi des paiements': 'Seguimiento de pagos',
    'Qui a payé, qui doit, au centime, sans tableur.': 'Quién ha pagado y quién debe, al céntimo, sin hoja de cálculo.',
    'On choisit la formule ensemble, en démo.': 'Elegimos el plan juntos, en la demo.',
    'Inscriptions, paiements, pièces, messages aux familles, licences, exports et saison suivante.': 'Inscripciones, pagos, justificantes, mensajes a las familias, exportaciones y temporada siguiente.',
    'Mini, plus les coachs, les salles, les effectifs, les événements, la liste d’attente et le site du club.': 'Mini, más los entrenadores, las salas, las plantillas, los eventos, la lista de espera y la web del club.',
    'Pro, plus Cluby, le site modifiable, les pièces lues par l’IA, le suivi des bons payeurs et la boutique.': 'Pro, más Cluby, la web modificable, los justificantes leídos por la IA, el seguimiento de buenos pagadores y la tienda.',
    'Questions sur les fonctionnalités': 'Preguntas sobre las funcionalidades', 'Faut-il installer quelque chose ?': '¿Hay que instalar algo?',
    'Non. OnCluby est une plateforme en ligne : le bureau l’ouvre dans son navigateur, les coachs et les familles passent par des liens.':
        'No. OnCluby es una plataforma en línea: la junta la abre en su navegador, los entrenadores y las familias entran con enlaces.',
    'Peut-on commencer avec une seule famille de fonctionnalités ?': '¿Se puede empezar con un solo bloque de funcionalidades?',
    'On en parle en démo : on part de ce qui vous prend le plus de temps, et on règle le reste avec vous.': 'Lo hablamos en la demo: partimos de lo que más tiempo te quita, y ajustamos el resto contigo.',
    'Les paiements passent-ils par le club ?': '¿Los pagos llegan al club?',
    'Les paiements par carte passent par Stripe et arrivent au club. La carte de la famille n’est jamais vue ni gardée par OnCluby. Les chèques et espèces s’enregistrent à la main.':
        'Los pagos con tarjeta pasan por Stripe y llegan al club. OnCluby nunca ve ni guarda la tarjeta de la familia. Las transferencias y el efectivo se anotan a mano.',
    'Cluby envoie-t-il des messages tout seul ?': '¿Cluby envía mensajes solo?', 'Non. Cluby prépare, le bureau relit et confirme. Rien ne part sans un clic.': 'No. Cluby prepara, la junta revisa y confirma. Nada sale sin un clic.',

    # --- formules
    'Choisissez ce que votre club ouvre : l’essentiel et la communication avec les familles, le terrain et les événements, ou la vente, le site modifiable et Cluby.':
        'Elige lo que abre tu club: lo esencial y la comunicación con las familias, el terreno de juego y los eventos, o la venta, la web modificable y Cluby.',
    'Les formules': 'Los planes', 'Inscriptions en ligne et séances d’essai': 'Inscripciones en línea y sesiones de prueba', 'Formulaire d’inscription sur mesure': 'Formulario de inscripción a medida',
    'Paiement par carte, ou échéancier encaissé par le club': 'Pago con tarjeta, o plazos cobrados por el club', 'Relance d’un bouton et suivi des paiements': 'Recordatorio con un botón y seguimiento de pagos',
    'Pièces justificatives, vérifiées par le bureau': 'Justificantes, revisados por la junta', 'Messages aux familles, par e-mail et WhatsApp': 'Mensajes a las familias, por correo y WhatsApp',
    'Cours et horaires, licences et exports': 'Clases y horarios, y exportaciones', 'Parler de Mini': 'Hablar de Mini',
    'Planning des coachs, salles et terrains': 'Horarios de entrenadores, salas y campos', 'Espace coach, convocations et compo du match': 'Espacio del entrenador, convocatorias y alineación',
    'Effectifs': 'Plantillas', 'Le site du club, à vos couleurs': 'La web del club, con tus colores', 'Parler de Pro': 'Hablar de Pro',
    'Cluby, l’assistant du bureau': 'Cluby, el asistente de la junta', 'Le site modifiable, avec Cluby': 'La web modificable, con Cluby', 'Pièces justificatives lues par l’IA': 'Justificantes leídos por la IA',
    'Bon ou mauvais payeur, d’un coup d’œil': 'Buen o mal pagador, de un vistazo', 'La boutique, en ligne et au comptoir': 'La tienda, en línea y en el mostrador', 'Parler de Pro Max IA': 'Hablar de Pro Max IA',
    'On choisit la formule ensemble, en démo, à partir de ce qui prend du temps à votre club.': 'Elegimos el plan juntos, en la demo, a partir de lo que le quita tiempo a tu club.',
    'Fonctionnalité': 'Funcionalidad', 'par fonctionnalité.': 'por funcionalidad.', 'Questions sur les formules': 'Preguntas sobre los planes',
    'Comment connaître le tarif de ma formule ?': '¿Cómo saber el precio de mi plan?',
    'Il dépend de votre club et de la formule choisie. Demandez une démo : on vous le donne pour votre association.': 'Depende de tu club y del plan elegido. Solicita una demo: te lo damos para tu asociación.',
    'Y a-t-il des frais d’installation ?': '¿Hay gastos de instalación?', 'Non, aucun frais d’installation.': 'No, ningún gasto de instalación.',
    'Peut-on changer de formule en cours de saison ?': '¿Se puede cambiar de plan durante la temporada?',
    'Oui. Le changement vaut pour la suite, sans effet rétroactif. En passant de Pro à Mini, le club perd ce que Pro ouvre.': 'Sí. El cambio vale a partir de ese momento, sin efecto retroactivo. Al pasar de Pro a Mini, el club pierde lo que abre Pro.',
    'Quand l’association est-elle en ligne ?': '¿Cuándo está en línea la asociación?',
    'En ligne en quinze jours, avec une pré-livraison au dixième jour pour tout valider ensemble.': 'En línea en quince días, con una entrega previa el décimo día para revisarlo todo juntos.',
    'Non. Le bureau ouvre OnCluby dans son navigateur, les coachs et les familles passent par des liens.': 'No. La junta abre OnCluby en su navegador, los entrenadores y las familias entran con enlaces.',

    # --- pour qui
    'Pour les clubs et associations': 'Para los clubes y las asociaciones', 'qui inscrivent.': 'que inscriben.',
    'Foot, judo, natation, danse, musique, théâtre : dès qu’il y a des inscriptions, des cours ou des équipes, et des cotisations, la plateforme prend le relais du bureau.':
        'Fútbol, judo, natación, danza, música, teatro: en cuanto hay inscripciones, clases o equipos, y cuotas, la plataforma descarga a la junta directiva.',
    'Deux grandes familles': 'Dos grandes familias', 'Les clubs de sport': 'Los clubes deportivos',
    'Équipes par année de naissance, convocations, compo du match, licences.': 'Equipos por año de nacimiento, convocatorias, alineación del partido.', '116 sports': '116 deportes',
    'Musique, théâtre et les autres': 'Música, teatro y los demás', 'Des cours, des niveaux, des professeurs, des salles : la rentrée sans fiches à recopier.': 'Clases, niveles, profesores, salas: el inicio de curso sin fichas que copiar.',
    '9 types d’association': '9 tipos de asociación', 'Les clubs de sport,': 'Los clubes deportivos,', 'de A à Z.': 'de la A a la Z.',
    'Cherchez le vôtre. S’il n’y est pas, OnCluby peut très probablement convenir quand même.': 'Busca el tuyo. Si no está, lo más probable es que OnCluby te sirva igualmente.',
    'Chercher un sport': 'Buscar un deporte', 'Football, judo, padel…': 'Fútbol, judo, pádel…',
    'Pas trouvé ? Écrivez-le à Cluby sur l’accueil : il vous dira si OnCluby convient.': '¿No lo encuentras? Escríbeselo a Cluby en la página de inicio: te dirá si OnCluby te sirve.',
    'Musique, théâtre': 'Música, teatro', 'et les autres.': 'y los demás.',
    'Les cours, les niveaux et les professeurs, inscrits en ligne.': 'Las clases, los niveles y los profesores, con inscripción en línea.',
    'Les chœurs, les choristes et les cotisations, sans cahier d’appel.': 'Los coros, los coristas y las cuotas, sin cuaderno de asistencia.',
    'Les ateliers par âge, la troupe et le spectacle, inscrits en ligne.': 'Los talleres por edad, la compañía y la función, con inscripción en línea.',
    'École de langues': 'Escuela de idiomas', 'Les groupes par niveau, les adultes et les attestations, en ligne.': 'Los grupos por nivel, los adultos y los certificados, en línea.',
    'Arts plastiques': 'Artes plásticas', 'Ateliers dessin, peinture, céramique : places, matériel et stages en ligne.': 'Talleres de dibujo, pintura, cerámica: plazas, material y cursos en línea.',
    'Club d’échecs': 'Club de ajedrez', 'L’école d’échecs, les adultes et les tournois, inscrits en ligne.': 'La escuela de ajedrez, los adultos y los torneos, con inscripción en línea.',
    'École de cirque': 'Escuela de circo', 'Baby cirque, ados, adultes : groupes, pièces et stages en ligne.': 'Peques, jóvenes, adultos: grupos, justificantes y campus en línea.',
    'MJC et centre social': 'Casa de cultura', 'Des dizaines d’ateliers, une seule inscription par famille.': 'Decenas de talleres, una sola inscripción por familia.',
    'Association de loisirs': 'Asociación de ocio', 'Adhésions, activités et sorties, réglées sans permanence.': 'Altas, actividades y salidas, pagadas sin horario de oficina.',
    'Chacun y trouve': 'Cada uno encuentra', 'sa place.': 'su sitio.', 'Le même club, vu par chacun avec ce qui le concerne.': 'El mismo club, visto por cada uno con lo que le toca.',
    'Le président et le bureau': 'La presidencia y la junta', 'Toute la saison sur un écran, et la main sur chaque envoi.': 'Toda la temporada en una pantalla, y el control de cada envío.',
    'Le trésorier au bureau du club': 'El tesorero en la oficina del club', 'Le trésorier': 'La tesorería', 'Les cotisations suivies au centime, sans tableur à refaire.': 'Las cuotas seguidas al céntimo, sin rehacer ninguna hoja de cálculo.',
    'Un coach parle à ses joueurs': 'Un entrenador habla con sus jugadores', 'Les coachs et professeurs': 'Los entrenadores y profesores',
    'L’appel et les convocations depuis le bord du terrain, sans compte.': 'La lista y las convocatorias a pie de campo, sin cuenta.',
    'Un père et son fils au bord du terrain': 'Un padre y su hijo junto al campo', 'Les familles et adhérents': 'Las familias y los socios',
    'L’inscription, les pièces et le paiement depuis le téléphone.': 'La inscripción, los justificantes y el pago desde el móvil.', 'Questions fréquentes': 'Preguntas frecuentes',
    'Mon sport ou mon activité n’est pas dans la liste : OnCluby peut-il convenir ?': 'Mi deporte o mi actividad no está en la lista: ¿puede servirme OnCluby?',
    'Probablement, s’il y a des inscriptions, des équipes, des cours ou des groupes, et des cotisations. Chaque équipe ou cours a sa discipline, son niveau, ses encadrants, sa salle, ses créneaux, ses places et son tarif : le formulaire d’inscription suit votre catalogue. Le plus simple est d’en parler en démo.':
        'Probablemente, si hay inscripciones, equipos, clases o grupos, y cuotas. Cada equipo o clase tiene su disciplina, su nivel, sus responsables, su sala, sus horarios, sus plazas y su precio: el formulario de inscripción sigue tu catálogo. Lo más sencillo es hablarlo en una demo.',
    'Les adultes peuvent-ils s’inscrire seuls ?': '¿Los adultos pueden inscribirse solos?',
    'Oui. Chaque cours est borné par années de naissance : un cours pour adultes s’ouvre aux années qui conviennent. Un adulte qui s’inscrit seul indique un contact d’urgence.':
        'Sí. Cada clase se define por años de nacimiento: una clase para adultos se abre a los años que correspondan. Un adulto que se inscribe solo indica un contacto de emergencia.',
    'Je suis adhérent, pas au bureau : que puis-je faire ?': 'Soy socio, no estoy en la junta: ¿qué puedo hacer?',
    'Transmettre OnCluby à votre club : un message court pour le bureau, à envoyer par WhatsApp ou par e-mail.': 'Recomendar OnCluby a tu club: un mensaje corto para la junta, para enviar por WhatsApp o por correo.',

    # --- ressources
    'Les ressources': 'Los recursos', 'du bureau bénévole.': 'de la junta directiva.',
    'Des guides pour les démarches de l’association, des articles sur le quotidien du bureau, et des outils pour y voir clair.':
        'Guías para el día a día del club, artículos sobre la vida de la junta directiva, y herramientas para ver claro.',
    'À la une': 'Destacado', 'Le trésorier d’un club devant son ordinateur': 'El tesorero de un club delante de su ordenador',
    'Les soirées du trésorier :': 'Las noches del tesorero:', 'où partent les heures.': 'adónde van las horas.',
    'Encaisser, relancer, pointer, exporter : ce qui occupe vraiment les soirées du trésorier, et ce qu’on peut lui retirer.': 'Cobrar, reclamar, cuadrar, exportar: lo que ocupa de verdad las noches del tesorero, y lo que se le puede quitar.',
    'Lire l’article': 'Leer el artículo', 'Les articles': 'Los artículos',
    'Relancer une cotisation sans se fâcher': 'Reclamar una cuota sin enfadarse', 'Le bon moment, le bon ton, et la relance qui part d’un clic.': 'El buen momento, el buen tono, y el recordatorio que sale con un clic.',
    'Les convocations du week-end, sans fil de messages': 'Las convocatorias del fin de semana, sin hilo de mensajes', 'Qui vient samedi, sans cinquante messages dans le groupe.': 'Quién viene el sábado, sin cincuenta mensajes en el grupo.',
    'Dossiers complets à la rentrée : demander moins': 'Expedientes completos al empezar: pedir menos', 'Moins de pièces, mieux demandées, et ce qui manque se voit.': 'Menos justificantes, mejor pedidos, y lo que falta se ve.',
    'Du papier au téléphone, l’inscription côté famille': 'Del papel al móvil, la inscripción vista por la familia', 'Ce que vit la famille quand l’inscription passe en ligne.': 'Lo que vive la familia cuando la inscripción pasa a internet.',
    'Garder ses bénévoles : retirer la paperasse': 'Conservar a los voluntarios: quitar el papeleo', 'Ce qui use un bureau, et comment l’alléger dès cette saison.': 'Lo que desgasta a una junta, y cómo aligerarlo desde esta temporada.',
    'La cotisation en plusieurs fois, sans vos soirées': 'La cuota en varios plazos, sin sacrificar tus noches', 'Étaler le paiement pour les familles, sans suivre chaque échéance à la main.': 'Repartir el pago para las familias, sin seguir cada plazo a mano.',
    'Le forum des associations : un stand qui inscrit': 'El foro de asociaciones: un estand que inscribe', 'Repartir du forum avec des inscriptions, pas avec des fiches.': 'Volver del foro con inscripciones, no con fichas.',
    'Vendre les maillots sans y laisser ses week-ends': 'Vender las camisetas sin dejarse los fines de semana', 'Commandes, tailles et retrait au club, sans tableur à part.': 'Pedidos, tallas y recogida en el club, sin hoja de cálculo aparte.',
    'Le temps rendu va au terrain, pas aux papiers': 'El tiempo recuperado va al campo, no a los papeles', 'Ce que fait un bureau quand l’administratif ne le dévore plus.': 'Lo que hace una junta cuando el papeleo ya no se la come.',
    'Les guides pratiques': 'Las guías prácticas', 'Les démarches de l’association, étape par étape.': 'La temporada del club, paso a paso.',
    'Passer les inscriptions en ligne en sept étapes': 'Pasar las inscripciones a internet en siete pasos', 'Rentrée d’une association : le rétroplanning dès avril': 'Inicio de temporada: planificarlo desde abril',
    'Le prix de la cotisation : le fixer, l’encaisser': 'El precio de la cuota: fijarlo, cobrarlo', 'Créer une association loi 1901 : les étapes': 'Crear una asociación de la ley de 1901: los pasos',
    'Trésorier d’association : rôle, règles, calendrier': 'Tesorero de una asociación: funciones, reglas, calendario', 'Assemblée générale : préparer, tenir, déclarer': 'Asamblea general: preparar, celebrar, declarar',
    'Subventions : les guichets et les chiffres': 'Subvenciones: las ventanillas y las cifras', 'Pass’Sport 2026-2027 : ce que fait l’association': 'Pass’Sport 2026-2027: lo que hace la asociación',
    'Certificat médical : ce que le club peut demander': 'Certificado médico: lo que el club puede pedir', 'Assurance d’association : obligatoire ou conseillé': 'Seguro de una asociación: obligatorio o recomendado',
    'OnCluby ou un tableur Excel ?': '¿OnCluby o una hoja de Excel?', 'Ce que le tableur fait bien, et où il coûte des soirées.': 'Lo que la hoja de cálculo hace bien, y dónde cuesta noches.',
    'Le calculateur du temps gagné': 'La calculadora del tiempo ganado', 'Une estimation selon la taille de votre club.': 'Una estimación según el tamaño de tu club.',
    'Adhérent ou parent ? Un message court pour le bureau.': '¿Socio, padre o madre? Un mensaje corto para la junta.',

    # --- mini-écrans
    'L’accueil du bureau : ce qui est encaissé et ce qui reste à faire': 'El inicio de la junta: lo cobrado y lo que queda por hacer', 'Lundi 30 novembre · semaine 13 sur 44': 'Lunes 30 de noviembre · semana 13 de 44',
    'Bonjour,': 'Hola,', '4 points à traiter.': '4 puntos por resolver.', 'Encaissé cette saison': 'Cobrado esta temporada', 'À faire': 'Por hacer', 'Familles en retard': 'Familias con retraso', 'Dossiers incomplets': 'Expedientes incompletos',
    'La liste des adhérents, filtrée par une recherche': 'La lista de socios, filtrada con una búsqueda', '109 joueurs': '109 jugadores', 'Perri': 'Pérez', 'Adam Perrin': 'Adrián Pérez', 'Né en 2013 · famille Perrin': 'Nacido en 2012 · familia Pérez',
    'M15 garçons': 'Cadete masculino', 'Aaron Clément': 'Aarón Crespo', 'Né en 2004': 'Nacido en 2004', 'Agathe Girard': 'Ainhoa García', 'Née en 2011': 'Nacida en 2010', 'M18 filles': 'Juvenil femenino',
    'Anaïs Renault': 'Ana Romero', 'Née en 2013': 'Nacida en 2012', 'M15 filles': 'Cadete femenino',
    'La liste d’attente : la place libérée est proposée au premier de la file': 'La lista de espera: la plaza libre se propone al primero de la cola', '3 demandes': '3 solicitudes', 'M11 mixte': 'Alevín mixto', 'Complet': 'Completo',
    '95 € la saison': '95 € la temporada', 'Sacha Gérard': 'Saúl Giménez', 'Paiements à l’heure': 'Paga a tiempo', 'Proposer': 'Proponer', 'Proposée · 48 h': 'Propuesta · 48 h', 'Eva Leroy': 'Eva León', 'Famille déjà venue': 'Ya fue socia',
    'Tom Durand': 'Tomás Durán', 'Nouveau': 'Nuevo', 'Rien n’est facturé avant que la famille accepte.': 'No se cobra nada hasta que la familia acepta.',
    'La boutique en ligne du club : un maillot choisi en taille L, ajouté au panier': 'La tienda en línea del club: una camiseta en talla L, añadida al carrito', 'Tout': 'Todo', 'Maillots': 'Camisetas', 'Sweats': 'Sudaderas', 'Accessoires': 'Accesorios',
    'Maillot domicile': 'Camiseta local', 'Sweat du club': 'Sudadera del club', 'Short de match': 'Pantalón de juego', 'Stock limité': 'Pocas unidades', 'Sac de sport': 'Bolsa de deporte', 'Maillot domicile · L ajouté au panier': 'Camiseta local · L añadida al carrito',
    'L’assistant Cluby prépare une relance, le bureau la confirme': 'El asistente Cluby prepara un recordatorio, la junta lo confirma', 'il propose, vous confirmez': 'él propone, tú confirmas',
    'Qui dois-je relancer en priorité ?': '¿A quién aviso primero?', '13 familles ont un retard, pour': '13 familias van con retraso, por', '. Je prépare la relance ?': '. ¿Preparo el recordatorio?', 'Relancer 13 familles': 'Avisar a 13 familias',
    '« Bonjour, la deuxième échéance est arrivée le 15 novembre… »': '«Hola, el segundo plazo venció el 15 de noviembre…»', 'Accepter': 'Aceptar', 'Ajuster': 'Ajustar',
    'L’espace coach sur téléphone : l’appel de l’entraînement': 'El espacio del entrenador en el móvil: la lista del entrenamiento', 'Jeudi 26 novembre · 2 équipes': 'Jueves 26 nov. · 2 equipos', 'Bonjour Claire,': 'Hola, Clara:', 'l’appel du soir.': 'la lista de hoy.',
    'Entraînement · Seniors féminines': 'Sénior femenino', '20 h – 22 h · Gymnase Jean-Moulin': '20:00 – 22:00 · Pabellón Municipal', 'Inès': 'Inés', 'Chloé': 'Carla', 'Manon': 'Marta', 'À pointer': 'Pendiente', 'Présente': 'Presente', 'Absente': 'Ausente', 'Appel enregistré': 'Lista guardada',
    'Le catalogue des cours et équipes : places occupées et tarifs': 'El catálogo de clases y equipos: plazas ocupadas y precios', 'Cours / Équipes': 'Clases / Equipos', '11 équipes': '11 equipos', '12 / 12 places · liste d’attente active': '12 / 12 plazas · lista de espera activa',
    'Seniors masculins': 'Sénior masculino', '12 / 14 places': '12 / 14 plazas', 'Ouvert': 'Abierto', 'M13 filles': 'Infantil femenino', '10 / 12 places': '10 / 12 plazas', 'Loisirs mixte': 'Ocio mixto', '14 / 20 places': '14 / 20 plazas',
    'Les justificatifs : les pièces contrôlées et celles à redemander': 'Los justificantes: los revisados y los que hay que volver a pedir', 'Justificatifs': 'Justificantes', '444 pièces': '444 docs.', 'Contrôlées': 'Revisados', 'À redemander': 'Por reclamar',
    'Arthur Rey': 'Arturo Rey', 'Certificat médical': 'Certificado médico', 'Manquante': 'Falta', 'Relancée': 'Reclamado', 'Lucas Bernard': 'Lucas Bernal', 'Photo d’identité': 'Foto de carné', 'Relancer les familles · 38': 'Avisar a las familias · 38',
    'Le formulaire d’inscription d’une famille, sur téléphone : le total se calcule à chaque choix': 'El formulario de inscripción de una familia, en el móvil: el total se calcula con cada elección', 'Inscription': 'Inscripción', 'Léa': 'Lucía', 'Le cours': 'La clase',
    'mercredi 15 h 30': 'miércoles 17:30', '+ Hugo': '+ Hugo', 'Baby volley · réduction famille': 'Minivoley · descuento hermanos', 'Total · en 3 fois sans frais': 'Total · en 3 plazos', 'Payer et valider': 'Pagar y confirmar',
    'Les inscriptions dans OnCluby : une nouvelle famille arrive et son dossier passe à payé': 'Las inscripciones en OnCluby: llega una familia nueva y su expediente pasa a pagado', '2026-2027 · se joue': '2026-2027', '97 dossiers cette saison · inscriptions ouvertes': '97 expedientes esta temporada · inscripciones abiertas',
    'M13 filles · nouvelle inscription': 'Infantil · nueva', 'Aucun versement': 'Sin pagos', 'Payé': 'Pagado', 'Cédric Besson': 'Carlos Blasco', '1 pièce à fournir': 'Falta 1', 'Elsa Picard': 'Elsa Prieto', 'En retard': 'Atrasado', 'Juliette Arnaud': 'Julia Arnau', 'École de volley': 'Escuela de voleibol',
    'La gestion des paiements : ce qui est encaissé, par moyen de paiement': 'La gestión de los pagos: lo cobrado, por medio de pago', 'Paiements': 'Pagos', 'novembre 2026': 'noviembre de 2026', 'Encaissé ce mois': 'Cobrado este mes', 'Chèque': 'Transferencia', '4 paiements': '4 pagos',
    'Virement': 'Efectivo', '1 paiement': '1 pago', 'Carte en ligne': 'Tarjeta en línea', 'par Stripe': 'con Stripe',
    'Le planning : un créneau déplacé, sans conflit': 'Los horarios: un entrenamiento cambiado, sin choques', '30 nov. – 6 déc.': '30 nov. – 6 dic.', 'Lun 30': 'Lun 30', 'Mer 2': 'Mié 2', 'Jeu 3': 'Jue 3', '18 h · Salle des Tilleuls': '18:00 · Sala Los Tilos', '14 h · Karim Benali': '17:00 · Karim Benali',
    '15 h 30 · Inès Morel': '17:30 · Inés Moreno', 'M13 garçons': 'Infantil masculino', '17 h · Thomas Leroux': '19:00 · Tomás León', 'Aucun conflit à ce nouvel horaire.': 'Ningún choque en este nuevo horario.', 'Annuler': 'Cancelar', 'Envoyer aux familles': 'Enviar a las familias',
    'Le site du club, et ce qu’on y montre': 'La web del club, y lo que muestra', 'VOLLEY CLUB DÉMO': 'CLUB VOLEIBOL DEMO', 'S’INSCRIRE ↗': 'INSCRIBIRSE ↗', 'Inscriptions en ligne': 'Inscripciones en línea', 'Équipes et horaires': 'Equipos y horarios', 'Publier': 'Publicar',
    'La fiche d’une équipe : son groupe WhatsApp est relié': 'La ficha de un equipo: su grupo de WhatsApp está conectado', 'Mercredi 15 h 30 · Gymnase Jean-Moulin · Inès Morel': 'Miércoles 17:30 · Pabellón Municipal · Inés Moreno', 'Groupe WhatsApp': 'Grupo de WhatsApp', 'Pas encore relié': 'Sin conectar', 'Relié': 'Conectado',
    'Lien du groupe': 'Enlace del grupo', 'Les convocations, les messages et l’espace coach l’ouvrent.': 'Las convocatorias, los mensajes y el espacio del entrenador lo abren.', 'Enregistrer le lien': 'Guardar el enlace',
}

# Une phrase dite autrement sur une page précise
PAR_FICHIER = {
    'index': {'Les inscriptions en ligne': 'Las inscripciones en línea', 'pour votre club.': 'para tu club.', 'Tout ce qu’il faut': 'Todo lo que hace falta'},
    'mini/accueil': {}, 'mini/adherents': {'Adhérents': 'Socios'},
    'mini/site': {'Boutique': 'Tienda'},
}

# Les morceaux qui changent de forme en espagnol (avant de traduire)
_ES = 'hreflang="es" lang="es"'
_FR = 'hreflang="fr" lang="fr"'
STRUCTURE = {
    '_entete': [
        (f'<a class="connexion langue" href="{{{{ES}}}}" {_ES} aria-label="Español">ES</a>', f'<a class="connexion langue" href="{{{{ES}}}}" {_FR} data-fr="1" aria-label="Français">{{{{BRUT:FR}}}}</a>'),
        (f'<a href="{{{{ES}}}}" {_ES}>Español</a>', f'<a href="{{{{ES}}}}" {_FR}>{{{{BRUT:Français}}}}</a>'),
        ('https://oncluby.com/comparatif/', 'https://oncluby.com/es/comparatif/'), ('https://oncluby.com/temps-gagne', 'https://oncluby.com/es/temps-gagne'),
        ('<a class="connexion" href="https://app.oncluby.com"', '<a class="connexion" href="https://app.oncluby.com/?langue=es"'), ('<a href="https://app.oncluby.com"', '<a href="https://app.oncluby.com/?langue=es"'),
    ],
    '_pied': [
        (f'<b>Français</b><a href="{{{{ES}}}}" {_ES}>Español</a>', f'<a href="{{{{ES}}}}" {_FR}>{{{{BRUT:Français}}}}</a><b>{{{{BRUT:Español}}}}</b>'),
        ('https://oncluby.com/demo', 'https://oncluby.com/es/demo'), ('https://oncluby.com/recommander', 'https://oncluby.com/es/recommander'),
        ('https://oncluby.com/mentions-legales', 'https://oncluby.com/es/mentions-legales'), ('https://oncluby.com/conditions', 'https://oncluby.com/es/conditions'),
        ('https://oncluby.com/confidentialite', 'https://oncluby.com/es/confidentialite'), ('https://oncluby.com/credits-photos', 'https://oncluby.com/es/credits-photos'),
    ],
    'index': [
        ('img/vie-benevole.jpg', 'img/vie-benevole-es.jpg'),
        ('https://oncluby.com/confidentialite', 'https://oncluby.com/es/confidentialite'),
        ('''data-mots='["votre club.","votre asso.","votre école de danse.","votre chorale.","votre club de judo."]\'''', '''data-mots='["tu club.","tu asociación.","tu escuela de danza.","tu coro.","tu club de judo."]\''''),
        # pas de liste des licences pour un club en Espagne
        ('''        <a class="carte-outil" href="fonctionnalites.html#piloter"><span class="pico">{{ICO:licence:pico}}</span><h3>Liste des licences</h3><p>Qui déclarer, prêt pour l’espace fédéral.</p><span class="plus" aria-hidden="true">{{ICO:fleche}}</span></a>\n''', ''),
    ],
    'fonctionnalites': [
        ('''            <div class="fonc"><b>Liste des licences</b><span>Qui déclarer, prêt pour l’espace fédéral.</span></div>\n''', ''),
        ('<span>{{ICO:licence}}</span></div>\n          <h2>Piloter.', '<span>{{ICO:fichier}}</span></div>\n          <h2>Piloter.'),
        ('<b>Aides déduites</b><span>Pass’Sport déduit à l’inscription, son code au dossier.</span>', '<b>{{BRUT:Descuentos aplicados}}</b><span>{{BRUT:Los descuentos por hermanos se aplican solos en la inscripción.}}</span>'),
    ],
    # la même photo, sans le mot « Bénévole » sur la veste
    'pour-qui': [('img/vie-benevole.jpg', 'img/vie-benevole-es.jpg')],
    'mini/famille': [('--l:4ch;--n:4', '--l:5ch;--n:5')],
    'mini/accueil': [('>15 770<', '>15.770<')],
    'ressources': [
        ('img/vie-benevole.jpg', 'img/vie-benevole-es.jpg'),
        ('https://oncluby.com/comparatif/', 'https://oncluby.com/es/comparatif/'), ('https://oncluby.com/temps-gagne', 'https://oncluby.com/es/temps-gagne'), ('https://oncluby.com/recommander', 'https://oncluby.com/es/recommander'),
        # les guides qui expliquent le droit français sont rangés à part, et c'est écrit
        ('        <a class="guide" href="guide-creer-association.html">Créer une association loi 1901 : les étapes<span>{{ICO:fleche}}</span></a>\n', ''),
        ('''        <a class="guide" href="guide-prix-cotisation-association.html">''', '''      </div>
      <div class="outils-tete apparait" style="margin-top:clamp(40px,5vw,64px)"><div style="display:flex;flex-direction:column;gap:10px"><h2>{{BRUT:Para asociaciones en Francia}}</h2><p class="chapeau">{{BRUT:Estas guías explican las reglas y los trámites franceses.}}</p></div></div>
      <div class="guides-l apparait">
        <a class="guide" href="guide-creer-association.html">Créer une association loi 1901 : les étapes<span>{{ICO:fleche}}</span></a>
        <a class="guide" href="guide-prix-cotisation-association.html">'''),
    ],
}

# --- le comparatif des formules (les mêmes lignes que le français, sans licences ni aides)
FONCS = [
    ('Inscribir', [('Inscripción en línea', 1), ('Formulario de inscripción a medida', 1), ('Sesiones de prueba', 1), ('Justificantes', 1), ('Renovaciones', 1), ('Lista de espera', 2), ('Justificantes leídos por la IA', 3)]),
    ('Cobrar', [('Pago en línea', 1), ('Recordatorio con un clic', 1), ('Descuentos aplicados', 1), ('Buen o mal pagador', 3)]),
    ('Organizar', [('Clases y horarios', 1), ('Temporada siguiente', 1), ('Horarios de entrenadores, salas y campos', 2), ('Espacio del entrenador', 2), ('Plantillas', 2), ('Convocatorias y alineación', 2), ('Eventos y campus', 2)]),
    ('Comunicar', [('Mensajes a las familias, correo y WhatsApp', 1), ('Web del club, con tus colores', 2), ('Web modificable, con Cluby', 3), ('Asistente Cluby', 3)]),
    ('Vender', [('Tienda en línea', 3), ('Venta en el mostrador', 3)]),
    ('Gestionar', [('Seguimiento de pagos', 1), ('Exportaciones contables', 1), ('Importación de archivos', 1)]),
]

# --- site.js : (français, espagnol) ou (début, fin, remplacement entre les deux, bornes comprises)
SITES = """const SITES = {
    volley: { nom: 'Club Voleibol Demo', logo: 'CV', adresse: 'club-voleibol-demo', c: ['#1E2DDB', '#D7F93B', '#fff'], photo: 'sport-volley.webp', titre: 'Sacar.<br><em>Ganar.</em>', phrase: 'Del minivoley al sénior, once equipos te esperan.', g: 'Equipos', voir: 'Ver los equipos', inscrits: 186, places: 14, jour: '14', mois: 'dic.', rdv: 'Sénior en casa', rdv2: 'Sábado, 20:00, pabellón del club', puces: ['Minivoley', 'Infantil', 'Cadete', 'Juvenil', 'Sénior', 'Ocio'], boutique: 'Tienda del club', produits: [['b-maillot-1.jpg', 'Camiseta', '35 €'], ['b-sweat-1.jpg', 'Sudadera', '42 €']], groupe: 'Infantil' },
    foot: { nom: 'Club de Fútbol Demo', logo: 'CF', adresse: 'club-futbol-demo', c: ['#14213D', '#F07A2A', '#fff'], photo: 'sport-football.webp', titre: 'Del benjamín<br><em>al sénior.</em>', phrase: 'Ocho equipos, con la ficha federativa en la cuota.', g: 'Equipos', voir: 'Ver los equipos', inscrits: 242, places: 8, jour: '7', mois: 'dic.', rdv: 'Cadete contra Estrella Demo', rdv2: 'Domingo, 10:30, campo municipal', puces: ['Prebenjamín', 'Benjamín', 'Alevín', 'Infantil', 'Cadete', 'Sénior', 'Veteranos'], boutique: 'Tienda del club', produits: [['b-maillot-2.jpg', 'Camiseta', '30 €'], ['b-short-1.jpg', 'Pantalón', '18 €']], groupe: 'Alevín' },
    danse: { nom: 'Estudio Danza Demo', logo: 'ED', adresse: 'estudio-danza-demo', c: ['#7A1F3D', '#FFC2D4', '#fff'], photo: 'sport-danse.webp', titre: 'El escenario<br><em>te espera.</em>', phrase: 'Clásico, jazz y hip-hop, con una clase de prueba gratis.', g: 'Clases', voir: 'Ver las clases', inscrits: 154, places: 11, jour: '21', mois: 'jun.', rdv: 'Gala de fin de curso', rdv2: 'Sábado, 18:00, teatro municipal', puces: ['Iniciación', 'Clásico', 'Jazz', 'Hip-hop', 'Contemporáneo', 'Adultos'], boutique: 'Gala y vestuario', produits: [['b-sweat-1.jpg', 'Sudadera', '38 €'], ['b-sac-1.jpg', 'Bolsa', '22 €']], groupe: 'Jazz, 8-10 años' },
    judo: { nom: 'Judo Club Demo', logo: 'JC', adresse: 'judo-club-demo', c: ['#111111', '#E63946', '#fff'], photo: 'sport-judo.webp', titre: 'El respeto,<br><em>luego la técnica.</em>', phrase: 'Seis grupos, de los peques a los adultos.', g: 'Grupos', voir: 'Ver los grupos', inscrits: 118, places: 6, jour: '18', mois: 'ene.', rdv: 'Paso de grado', rdv2: 'Sábado, 14:00, en el dojo', puces: ['Peques', 'Benjamín', 'Alevín', 'Infantil', 'Cadete', 'Adultos'], boutique: 'Tienda del dojo', produits: [['b-sac-1.jpg', 'Bolsa', '25 €'], ['b-sweat-1.jpg', 'Sudadera', '40 €']], groupe: 'Benjamín' },
    musique: { nom: 'Escuela de Música Demo', logo: 'EM', adresse: 'escuela-musica-demo', c: ['#3B2667', '#F2C14E', '#fff'], photo: 'sport-musique.webp', titre: 'Cada alumno<br><em>tiene su voz.</em>', phrase: 'Veintidós clases para niños, jóvenes y adultos.', g: 'Clases', voir: 'Ver las clases', inscrits: 201, places: 9, jour: '13', mois: 'dic.', rdv: 'Concierto de Navidad', rdv2: 'Sábado, 17:00, auditorio', puces: ['Iniciación', 'Piano', 'Guitarra', 'Canto', 'Batería', 'Coro'], boutique: 'Tienda de la escuela', produits: [['b-sweat-1.jpg', 'Sudadera', '36 €'], ['b-sac-1.jpg', 'Bolsa', '20 €']], groupe: 'Piano, principiante' },
    natation: { nom: 'Club Natación Demo', logo: 'CN', adresse: 'club-natacion-demo', c: ['#0B5C66', '#7FE3E0', '#fff'], photo: 'sport-natation.webp', titre: 'A la piscina<br><em>grande.</em>', phrase: 'Nueve grupos, de la escuela de natación a los másters.', g: 'Grupos', voir: 'Ver los grupos', inscrits: 264, places: 12, jour: '11', mois: 'ene.', rdv: 'Encuentro del club', rdv2: 'Domingo, 9:00, piscina municipal', puces: ['Escuela', 'Alevín', 'Infantil', 'Júnior', 'Máster', 'Aquagym'], boutique: 'Tienda del club', produits: [['b-sac-1.jpg', 'Bolsa', '24 €'], ['b-sweat-1.jpg', 'Sudadera', '39 €']], groupe: 'Escuela' },
  }
  const typesClub"""
SUJETS = """const SUJETS = [
    { nom: 'Las inscripciones', mots: ['inscri', 'expediente', 'socio', 'justificante', 'certificado', 'formulario', 'familia'],
      dit: 'Las familias se inscriben solas, con <b>un solo formulario para toda la familia</b>. El expediente llega completo a la junta, y lo que falta se ve enseguida.' },
    { nom: 'Los pagos', mots: ['cuota', 'pago', 'pagar', 'dinero', 'cobr', 'retras', 'atras', 'recordatorio', 'tesor', 'transferencia', 'impag', 'plazo'],
      dit: 'Tarjeta, transferencia o efectivo, <b>en 1 a 10 plazos</b>, en las fechas que fija el club. Ves quién ha pagado, y el recordatorio sale con un clic.' },
    { nom: 'Los horarios', mots: ['horario', 'sala', 'entrenamiento', 'campo', 'pabell', 'calendario', 'pista'],
      dit: 'Horarios, salas y entrenadores en una misma semana. <b>Un choque se ve antes de confirmarlo</b>, y los horarios llegan a las familias cuando tú lo decides.' },
    { nom: 'Las familias y WhatsApp', mots: ['correo', 'mail', 'mensaje', 'whatsapp', 'convoc', 'comunic', 'padre', 'madre', 'entrenador', 'partido', 'avisar'],
      dit: 'Cada equipo tiene <b>su grupo de WhatsApp conectado</b>, las convocatorias salen por equipo y las familias responden si vienen o no, sin cuenta.' },
    { nom: 'La tienda', mots: ['tienda', 'camiseta', 'venta', 'vender', 'stock', 'equipaci', 'puesto'],
      dit: 'Camisetas y equipaciones <b>vendidas en línea o en el puesto</b>, con el stock siempre al día.' },
    { nom: 'La web del club', mots: ['web', 'página', 'pagina', 'foto', 'internet', 'sitio'],
      dit: 'La web del club, con tus colores. <b>Se modifica haciendo clic encima</b> y está conectada a las inscripciones.' },
  ]
  const ECRANS"""
JS = [
    ('const SITES = {', 'const typesClub', SITES),
    ('const SUJETS = [', 'const ECRANS', SUJETS),
    ("toLocaleString('fr-FR')", "toLocaleString('es-ES')"),
    ("'Création du site…'", "'Creando la web…'"), ("'Site prêt'", "'Web lista'"),
    ("s.g === 'Cours' ? 'Nos cours' : 'Nos ' + s.g.toLowerCase()", "s.g === 'Clases' ? 'Nuestras clases' : 'Nuestros ' + s.g.toLowerCase()"),
    ("' inscrits'", "' inscritos'"), ("' places encore libres'", "' plazas libres'"),
    ("s.g === 'Cours' ? 'Cours' :", "s.g === 'Clases' ? 'Clase' :"),
    ("'Validé par le bureau'", "'Confirmado por la junta'"),
    ("(n > 1 ? ' activités' : ' activité')", "(n > 1 ? ' actividades' : ' actividad')"),
    ("'Bonjour, je voudrais une démo d’OnCluby pour notre association.'", "'Hola, me gustaría una demo de OnCluby para nuestra asociación.'"),
    ("'Association : '", "'Asociación: '"), ("'Nom : '", "'Nombre: '"), ("'Rôle : '", "'Papel: '"), ("'Pour me recontacter : '", "'Para contactarme: '"), ("'Message : '", "'Mensaje: '"),
    ("'Démo OnCluby'", "'Demo OnCluby'"),
    ("['prix', 'coût', 'cout', 'coûte', 'tarif', 'combien', 'cher', 'abonnement', 'devis', 'formule']", "['precio', 'coste', 'cuesta', 'tarifa', 'cuánto', 'cuanto', 'caro', 'suscripci', 'presupuesto', 'plan ', 'planes']"),
    ("['démo', 'demo', 'contact', 'appel', 'rappel', 'rendez', 'essayer', 'tester', 'parler', 'oui']", "['demo', 'contact', 'llam', 'cita', 'probar', 'hablar', 'sí', 'si ']"),
    ("['Président ou présidente', 'Trésorier ou trésorière', 'Secrétaire', 'Coach ou encadrant', 'Autre']", "['Presidente o presidenta', 'Tesorero o tesorera', 'Secretario o secretaria', 'Entrenador o entrenadora', 'Otro']"),
    ("'Écrivez votre message…'", "'Escribe tu mensaje…'"),
    ("'Oui, être rappelé'", "'Sí, que me llamen'"), ("'Une autre question'", "'Otra pregunta'"), ("'Je vous écoute. Posez-la ici, ou choisissez :'", "'Te escucho. Escríbela aquí, o elige:'"),
    ("'Le plus parlant, c’est de vous le montrer sur votre club, en trente minutes. <b>On vous rappelle pour caler la démo ?</b>'", "'Lo mejor es enseñártelo con tu club, en treinta minutos. <b>¿Te llamamos para fijar la demo?</b>'"),
    ("'Le tarif dépend de votre club et de la formule : Mini, Pro ou Pro Max IA. <b>Pour vous le donner, on vous rappelle ?</b> Il me faut juste quelques informations.'", "'El precio depende de tu club y del plan: Mini, Pro o Pro Max IA. <b>Para dártelo, ¿te llamamos?</b> Solo necesito unos datos.'"),
    ("'Avec plaisir. <b>Votre prénom et votre nom ?</b>'", "'Con mucho gusto. <b>¿Tu nombre y tus apellidos?</b>'"), ("'Prénom et nom'", "'Nombre y apellidos'"),
    ("`Merci ${echapper(contact.prenom)}. <b>Le nom de votre club ou de votre association ?</b>`", "`Gracias, ${echapper(contact.prenom)}. <b>¿El nombre de tu club o de tu asociación?</b>`"), ("'Nom du club'", "'Nombre del club'"),
    ("'Votre rôle au club'", "'Tu papel en el club'"), ("`Noté pour ${echapper(contact.club)}. <b>Quel est votre rôle au club ?</b>`", "`Anotado: ${echapper(contact.club)}. <b>¿Cuál es tu papel en el club?</b>`"),
    ("'Dernière chose : <b>un e-mail ou un numéro de téléphone</b> pour vous rappeler ?'", "'Una última cosa: <b>¿un correo o un teléfono</b> para llamarte?'"), ("'E-mail ou téléphone'", "'Correo o teléfono'"),
    ("'Ajouter un mot à votre demande ? (facultatif)'", "'¿Añadir algo a tu solicitud? (opcional)'"),
    ("Votre demande pour <b>${echapper(contact.club)}</b> est arrivée chez nous : on vous recontacte pour fixer la démo.", "Tu solicitud para <b>${echapper(contact.club)}</b> nos ha llegado: te contactamos para fijar la demo."),
    ("L’envoi n’est pas passé, mais votre message est déjà écrit :", "El envío no ha funcionado, pero tu mensaje ya está escrito:"),
    ("`Merci ${echapper(contact.prenom)}. ", "`Gracias, ${echapper(contact.prenom)}. "),
    ('Envoyer par WhatsApp', 'Enviar por WhatsApp'), ('Envoyer par e-mail', 'Enviar por correo'),
    ("'Je n’ai pas reconnu un e-mail ou un numéro. Vous pouvez réessayer ?'", "'No he reconocido un correo ni un teléfono. ¿Puedes probar otra vez?'"),
    ("C’est ajouté à votre demande.", "Añadido a tu solicitud."),
    ("'Bonne question. OnCluby est <b>la plateforme en ligne qui gère l’administratif du club</b> : inscriptions, paiements, planning, familles et site. Le plus simple est d’en parler avec votre club en tête. <b>On vous rappelle ?</b>'", "'Buena pregunta. OnCluby es <b>la plataforma en línea que gestiona lo administrativo del club</b>: inscripciones, pagos, horarios, familias y web. Lo más sencillo es hablarlo pensando en tu club. <b>¿Te llamamos?</b>'"),
]
