/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: chlepain <chlepain@learner.42.tech>        +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/05/01 09:22:56 by chlepain          #+#    #+#             */
/*   Updated: 2026/05/01 09:28:53 by chlepain         ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

static char	*extract_char(int fd)
{
	char	*buff_temp;
	ssize_t	read_bytes;

	buff_temp = malloc(sizeof(char) * (BUFFER_SIZE + 1));
	if (buff_temp == NULL)
		return (NULL);
	read_bytes = read(fd, buff_temp, BUFFER_SIZE);
	if (read_bytes <= 0)
	{
		free(buff_temp);
		return (NULL);
	}
	buff_temp[read_bytes] = '\0';
	return (buff_temp);
}

static char	*read_and_stock(int fd, char *static_str)
{
	char	*buff_temp;
	char	*temp;

	while (ft_strchr(static_str, '\n') == NULL)
	{
		buff_temp = extract_char(fd);
		if (buff_temp == NULL)
		{
			if (static_str != NULL && static_str[0] == '\0')
			{
				free(static_str);
				return (NULL);
			}
			return (static_str);
		}
		temp = static_str;
		static_str = ft_strjoin(static_str, buff_temp);
		free(buff_temp);
		free(temp);
		if (static_str == NULL)
			return (NULL);
	}
	return (static_str);
}

static char	*extract_line(char *str)
{
	char	*line;
	char	*nl;

	if (str == NULL)
		return (NULL);
	nl = ft_strchr(str, '\n');
	if (nl == NULL)
		line = ft_substr(str, 0, ft_strlen(str));
	else
		line = ft_substr(str, 0, nl - str + 1);
	return (line);
}

static char	*update_static(char *str)
{
	char	*line;
	char	*nl;

	nl = ft_strchr(str, '\n');
	if (nl == NULL)
	{
		free(str);
		return (NULL);
	}
	else
		line = ft_substr(str, nl - str + 1, ft_strlen(str));
	free(str);
	return (line);
}

char	*get_next_line(int fd)
{
	static char	*static_str;
	char		*line;

	if (fd < 0 || BUFFER_SIZE == 0)
		return (NULL);
	static_str = read_and_stock(fd, static_str);
	if (static_str == NULL)
	{
		static_str = NULL;
		return (NULL);
	}
	line = extract_line(static_str);
	if (line == NULL)
	{
		free(static_str);
		static_str = NULL;
		return (NULL);
	}
	static_str = update_static(static_str);
	return (line);
}
/*
#include <unistd.h>
#include <fcntl.h>
#include <stdio.h>

int	main(void)
{
	int		fd;
	char	*line;
	int		num;

	printf("\n--- Test 1 : fichier basique ---\n");
	fd = open("test1.txt", O_RDONLY);
	if (fd == -1)
	{
		printf("Erreur ouverture test1.txt\n");
		return (1);
	}
	while ((line = get_next_line(fd)) != NULL)
	{
		printf("%s", line);
		free(line);
	}
	close(fd);

	printf("\n--- Test 2 : fichier vide ---\n");
	fd = open("test2.txt", O_RDONLY);
	if (fd == -1)
	{
		printf("Erreur ouverture test2.txt\n");
		return (1);
	}
	while ((line = get_next_line(fd)) != NULL)
	{
		printf("%s", line);
		free(line);
	}
	close(fd);
	printf("(rien au-dessus = OK)\n");

	return (0);
	}*/
