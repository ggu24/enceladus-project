function R = onEllipsoid(az, el, ax)
% Octave ne voit pas les fonctions locales definies en fin de script (landing.m) : meme
% fonction en fichier separe. Point (az, el) de l'ellipsoide de demi-axes ax.
R = [ax(1)*cos(el)*cos(az); ax(2)*cos(el)*sin(az); ax(3)*sin(el)];
end
